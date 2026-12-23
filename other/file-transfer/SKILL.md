---
disable-model-invocation: true
name: file-transfer
description: Upload, download, and delete files using filez.on-eva.io with curl; retain deletion links automatically or choose automatic expiry.
---

# File transfer

Use `https://filez.on-eva.io/` for direct machine-to-machine transfers. Its homepage states a 499.99 MB upload limit. A 209,922,807-byte MP4 uploaded in 8.5 seconds in one live test; direct HEAD and byte-range GET worked. Speed and availability vary. No account is needed.

## Upload

Always include `Max-Days: 1` on uploads unless the user explicitly requests another retention period. This is the default safety net even if the deletion receipt is lost. Main upload example:

```bash
curl -fS --connect-timeout 10 --max-time 120 -H 'Max-Days: 1' -D <headers-file> -T <local-file> 'https://filez.on-eva.io/<URL-encoded-basename>'
```

Do not build the upload URL from an unescaped filename: spaces and reserved characters must be percent-encoded. The response body is the download URL; the `X-Url-Delete` response header is a separate, private deletion URL. Capture both on the same request. Verify HTTP success and the presence of both URLs before reporting that the upload can be deleted later. Never publish the deletion URL with the download URL.

For each successful upload, save a private receipt containing the local filename, download URL, deletion URL, and upload time under `~/.local/state/file-transfer/`. Create this directory with mode 700 and each receipt with mode 600. Key the receipt by the unique path segment in the returned download URL, not the filename. Read the receipt to delete later; the user need only keep the normal download link. If a receipt is missing, do not invent a token or claim that the download link permits deletion. If the user asks not to retain a deletion capability, skip the receipt and use the expiry settings below.

The default `Max-Days: 1` expires the file after one day. Optionally add `-H 'Max-Downloads: 1'` to remove it after one download. Neither provides early manual deletion without the private deletion URL. Avoid `Max-Downloads: 1` when HEAD checks, range checks, or multiple recipient machines could consume the only allowed access. `Max-Hours` is not documented; do not use it.

## Download and verify

Use `curl -fL --connect-timeout 10 -o <local-file> '<download-url>'`. For a non-destructive availability check, use HEAD and compare `Content-Length` to the local file size; if range support is advertised, a small GET with `--range 0-1023` can confirm bytes without fetching the whole file. Do not use either check on a one-download link. For important transfers, compare SHA-256 checksums on both machines after downloading.

## Delete

Look up the saved receipt using the download URL's unique path segment. Confirm that the receipt's download URL matches the requested file and that its deletion URL belongs to `https://filez.on-eva.io/`. Deletion is irreversible: only send `curl -fS -X DELETE '<saved-deletion-url>'` when the user explicitly asks to delete that file. Confirm the original download URL returns HTTP 404 after deletion, then remove its receipt. Do not delete other files or treat expiry as immediate deletion.

The Transfer.sh project documents the `X-Url-Delete` header and `DELETE` method. On filez.on-eva.io, a small test upload returned that header; deleting via its URL returned HTTP 200 and then HEAD on the download URL returned HTTP 404. An earlier 200 MiB upload did not capture its deletion header, so that particular upload cannot be deleted through this workflow.
