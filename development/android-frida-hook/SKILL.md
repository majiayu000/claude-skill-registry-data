---
name: android-frida-hook
description: >-
  Generates production-grade Frida 16 and Frida 17 instrumentation scripts for authorized Android app reverse engineering.
  Use when writing Frida Java or Native hooks, fixing Frida 17 API crashes (Memory.readUtf8String removal, bridge loading),
  inspecting overloaded or obfuscated Java methods, hooking dynamically loaded DEX, or diagnosing SSL Pinning and proxy detection.
---

# Android Frida Hooking & Runtime Triage SOP (Frida 16/17 Safe)

LLMs frequently generate broken Frida scripts due to **Frida 17 breaking API changes**, uninspected Java method overloads, raw `byte[]` UTF-8 corruption, and premature hooks before `DexClassLoader` or `System.loadLibrary` runs. Follow every rule below when authoring or debugging Android Frida scripts.

- **Bundled Frida 17 Swiss-Army Script**: [frida17_android_swiss_army.js](./scripts/frida17_android_swiss_army.js)

---

## Rule 1: Mandatory Frida 17 Compatibility Guardrails

Frida 17.0+ removed legacy `Memory.*` static helpers and decoupled language bridges in custom compiled agents:

| Deprecated / Broken in Frida 17 (NEVER WRITE) | Correct Frida 16 & 17 Idiom (ALWAYS WRITE) |
| :--- | :--- |
| `Memory.readUtf8String(p)` | `p.readUtf8String()` |
| `Memory.readCString(p)` | `p.readCString()` |
| `Memory.readByteArray(p, len)` | `p.readByteArray(len)` |
| `Memory.writeByteArray(p, bytes)` | `p.writeByteArray(bytes)` |
| `Memory.readPointer(p)` | `p.readPointer()` |
| `Module.findExportByName("libc.so", "open")` (Frida 17 prefers instance call) | `Process.getModuleByName("libc.so").findExportByName("open")` (or `Module.findGlobalExportByName("open")` on 17+) |

> **Frida 17 Bridge Check**: If `typeof Java === "undefined"` inside an embedded gadget or custom agent, compile with `frida-compile` importing `frida-java-bridge` (`import Java from "frida-java-bridge";`), or verify `frida-server` matches the host `frida-tools` major version (`17.x` <-> `17.x`).

---

## Rule 2: Never Hook Overloaded Java Methods Blindly

Obfuscated Android apps (`a.b.c(String, byte[], int)`) routinely overload method names 5–20 times. Calling `Cls.a.implementation = ...` without `.overload(...)` throws an immediate runtime exception.

Always iterate `.overloads` dynamically when exact parameter types are unconfirmed, and serialize `byte[]` safely as both Hex and printable preview:

```javascript
function bytesToHex(javaBytes, maxBytes = 256) {
  if (!javaBytes) return "null";
  const u8 = Java.array("byte", javaBytes);
  const limit = Math.min(u8.length, maxBytes);
  const hex = Array.from({ length: limit }, (_, i) => ((u8[i] & 0xff).toString(16).padStart(2, "0"))).join("");
  return u8.length > limit ? `${hex}...(+${u8.length - limit}B)` : hex;
}

function hookAllOverloads(className, methodName, printStack = false) {
  Java.perform(() => {
    const Target = Java.use(className);
    const Throwable = Java.use("java.lang.Throwable");
    const Log = Java.use("android.util.Log");

    if (!Target[methodName]) {
      console.log(`[!] Method ${methodName} not found on ${className}`);
      return;
    }

    Target[methodName].overloads.forEach((ov, idx) => {
      const sig = ov.argumentTypes.map(t => t.className).join(", ");
      console.log(`[+] Hooking ${className}.${methodName}(${sig}) [#${idx}]`);

      ov.implementation = function (...args) {
        const formattedArgs = args.map((arg, i) => {
          if (arg === null || arg === undefined) return `arg${i}=null`;
          if (sig.split(", ")[i] === "[B") return `arg${i}(hex)=${bytesToHex(arg)}`;
          return `arg${i}=${arg}`;
        });
        const ret = ov.apply(this, args);
        const retStr = (ov.returnType.className === "[B") ? bytesToHex(ret) : String(ret);
        console.log(`\n[*] ${className}.${methodName}(${formattedArgs.join(", ")}) => ${retStr}`);
        if (printStack) {
          console.log(Log.getStackTraceString(Throwable.$new()));
        }
        return ret;
      };
    });
  });
}
```

---

## Rule 3: Handling Packed Apps & Dynamic `DexClassLoader`

If `Java.use("com.target.SignUtil")` throws `ClassNotFoundException`, **do not guess the class doesn't exist**—commercial apps often load business DEX via secondary `ClassLoader`s (`InMemoryDexClassLoader`, `DexClassLoader`, or packed `Application.attachBaseContext`):

```javascript
Java.perform(() => {
  Java.enumerateClassLoaders({
    onMatch(loader) {
      try {
        if (loader.findClass("com.target.SignUtil")) {
          Java.classFactory.loader = loader;
          console.log(`[+] Switched active ClassLoader to: ${loader}`);
        }
      } catch (_) {}
    },
    onComplete() {}
  });
});
```

---

## Rule 4: Authorized Network, Android 14+ System CA & Proxy/VPN Detection Triage

When an Android app shows `"Network Error"` or **0 captured flows** while a MITM proxy is active, check host routing and Android 14+ system trust first, then inspect the 3 app-side layers in order:

0. **Host Firewall, Android 14+ APEX System CA & Cached QUIC (`MuProxy` / `muscrcpy-mcp` Baseline)**:
   - **Android 14+ Conscrypt APEX Store**: Apps targeting API 24+ ignore user-installed CAs by default, and Android 14+ reads system CAs from `/apex/com.android.conscrypt/cacerts` (not only `/system/etc/security/cacerts`). On rooted test devices, use `MuScrcpy` 1-click System CA (`muscrcpy_android_cert_and_proxy` `action="install_system_ca"`), which bind-mounts a `tmpfs` with merged system certs + `<subject_hash_old>.0` into both paths and propagates into Zygote + running app mount namespaces via `nsenter -t <pid> -m`.
   - **Host Firewall Blocking LAN Proxy (`adb reverse` Bypass)**: If macOS/Windows firewall drops incoming LAN connections from `<Phone_IP>` to `<Host_IP>:8080`, route the proxy over ADB loopback (`adb reverse tcp:8080 tcp:8080` + `settings put global http_proxy 127.0.0.1:8080` — handled automatically by `MuScrcpy`).
   - **Cached HTTP/3 QUIC `Alt-Svc` Sessions**: Apps using Cronet/OkHttp cache `Alt-Svc: h3=":443"` on disk and continue sending UDP QUIC (bypassing HTTP/TCP proxy). Run `muscrcpy_clear_cache` (`target="android_app"`, `package_name=<pkg>`) and cold-restart the app while `MuProxy` strips `Alt-Svc` headers.
1. **Proxy / VPN Environment Checks**:
   - `System.getProperty("http.proxyHost")` / `"http.proxyPort"` -> return `null` / `""`.
   - `NetworkInterface.getName()` -> inspect callers checking `"tun0"`, `"ppp0"`, or `"wlan0"` VPN flags.
   - `ConnectivityManager.getNetworkCapabilities(...)` -> `hasTransport(NetworkCapabilities.TRANSPORT_VPN)` (`0x4`).
2. **Java/Conscrypt Trust & Pinning**:
   - `com.android.org.conscrypt.TrustManagerImpl.checkTrustedRecursive` (Android 7+ system CA check).
   - `okhttp3.CertificatePinner.check` (note: often ProGuard/R8-obfuscated; locate in `jadx-ai-mcp` by searching `"Certificate pinning failure!"` or `"sha256/"`).
3. **Cronet / Conscrypt Native Engine (`libsscronet.so`, `libcronet.*.so`, `libboringssl.so`)**:
   - Search loaded modules via `Process.enumerateModules().filter(m => /ssl|cronet|boring|quic|net/i.test(m.name))`.
   - Disable QUIC/HTTP3 early or hook BoringSSL `SSL_CTX_set_custom_verify` / `ssl_crypto_x509_session_verify_cert_chain`.

---

## Verification Steps
1. If `jadx-ai-mcp` is available, search string constants (`"sha256/"`, `"X-Sign"`, `System.loadLibrary`) **before** writing hooks so class and method signatures are exact.
2. Run `frida -U -f <package> -l hook.js` (or `frida -D <adb_serial> -f <package> -l hook.js` when multiple USB / Wi-Fi ADB `ip:5555` devices are attached — note that Wi-Fi ADB forwards Frida natively via the ADB serial without requiring `-H ip:27042`) in spawn mode for early initialization (`JNI_OnLoad`, `CertificatePinner` builder), or `-F` (attach foreground) for post-login UI actions to avoid startup anti-Frida sweeps.
