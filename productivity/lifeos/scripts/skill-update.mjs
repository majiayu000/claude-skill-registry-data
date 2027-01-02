import { randomUUID } from 'node:crypto';
import { mkdir, readFile, rename, writeFile } from 'node:fs/promises';
import { homedir } from 'node:os';
import { join } from 'node:path';

const versionPattern = /^\d+\.\d+\.\d+$/;
export async function skillUpdateNotice(installed, source) {
  if (!versionPattern.test(installed) || !['bundle', 'github'].includes(source)) return;
  try {
    const directory = join(process.env.XDG_CACHE_HOME || join(homedir(), '.cache'), 'lifeos');
    const cache = join(directory, 'skill-version-' + source + '.json');
    const previous = await readFile(cache, 'utf8')
      .then(JSON.parse)
      .catch(() => null);
    let latest = previous?.latest;
    const age = Date.now() - previous?.checked;
    if (!(age >= 0 && age < 7 * 86400000 && versionPattern.test(latest))) {
      const url =
        source === 'bundle'
          ? 'https://registry.npmjs.org/@life-os%2fcli/latest'
          : 'https://raw.githubusercontent.com/quanru/lifeos-skill/main/SKILL.md';
      const response = await fetch(url, { signal: AbortSignal.timeout(1000) });
      if (!response.ok) return;
      latest =
        source === 'bundle'
          ? (await response.json()).lifeosSkillVersion
          : (await response.text()).match(/^version:\s*["']?(\d+\.\d+\.\d+)["']?\s*$/m)?.[1];
      if (!versionPattern.test(latest)) return;
      await mkdir(directory, { recursive: true, mode: 0o700 });
      const temp = cache + '.' + randomUUID();
      await writeFile(temp, JSON.stringify({ checked: Date.now(), latest }), { mode: 0o600 });
      await rename(temp, cache);
    }
    const current = installed.split('.').map(Number);
    const next = latest.split('.').map(Number);
    const index = current.findIndex((part, position) => part !== next[position]);
    if (index >= 0 && next[index] > current[index]) return { installed, latest, prompt: '更新 LifeOS Skill' };
  } catch {
    return;
  }
}
