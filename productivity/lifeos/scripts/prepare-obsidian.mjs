import { createHash, randomBytes } from 'node:crypto';
import { lstat, mkdir, mkdtemp, realpath, rename, rm, stat, writeFile } from 'node:fs/promises';
import { isAbsolute, join, parse } from 'node:path';

const plugins = [
  {
    id: 'dataview',
    repo: 'blacksmithgu/obsidian-dataview',
    version: '0.5.68',
    assets: {
      'main.js': '794e9eaede73920bb8d54b0eda4f5de2182d698cc638774500f24f14bcd4da0b',
      'manifest.json': '9235db47112da81b85591c79ecb9ae2574e5e72207056e976472f90616286185',
      'styles.css': '3306dd9032e00f989ba7233a37fd255bc4d3f4340cee661762e952f3f6aa1de9',
    },
  },
  {
    id: 'obsidian-tasks-plugin',
    repo: 'obsidian-tasks-group/obsidian-tasks',
    version: '8.7.0',
    assets: {
      'main.js': '05e9873a1e9f5e15fb72c267acace78a842e85513a95b0fd7b66d468c58ecb7f',
      'manifest.json': 'cd6775f25e2493ed29f3bae87cd6aef6285fbc191b7e45402d841446c5565e95',
      'styles.css': '86e297402737a64d1d2f1cd03dd2a5c411472268cb44d5fc5332fecd1b7deaf3',
    },
  },
  {
    id: 'periodic-para',
    repo: 'quanru/obsidian-lifeos',
    version: '1.29.3',
    assets: {
      'main.js': '37c7746979c46a005b1e7390c21ffa67fcda138cdc38d575cd5e446b6079344e',
      'manifest.json': 'd47a6f4ce3f800a818befae2dd03ed48ee1ce99506062d929178b01a455a7c22',
      'styles.css': 'f78902ce67a7d74332deb534ce02509cc197f4cda9bdf9aba1fe0c345e590465',
    },
  },
];

function initialWorkspace() {
  const id = () => randomBytes(8).toString('hex');
  const tabs = (type) => ({
    id: id(),
    type: 'tabs',
    children: [{ id: id(), type: 'leaf', state: { type, state: {} } }],
  });
  const mainTab = tabs('empty');
  return {
    main: { id: id(), type: 'split', direction: 'vertical', children: [mainTab] },
    left: {
      id: id(),
      type: 'split',
      direction: 'vertical',
      width: 320,
      children: [tabs('periodic-para'), tabs('file-explorer')],
    },
    right: { id: id(), type: 'split', direction: 'vertical', collapsed: true, children: [tabs('backlink')] },
    active: mainTab.children[0].id,
    lastOpenFiles: [],
  };
}

async function exists(path) {
  try {
    await lstat(path);
    return true;
  } catch (error) {
    if (error.code === 'ENOENT') return false;
    throw error;
  }
}

async function installPlugin(stage, { id, repo, version, assets }) {
  const directory = join(stage, 'plugins', id);
  await mkdir(directory, { recursive: true });
  for (const [name, digest] of Object.entries(assets)) {
    const url = 'https://github.com/' + repo + '/releases/download/' + version + '/' + name;
    const response = await fetch(url, { signal: AbortSignal.timeout(90000) });
    if (!response.ok) throw new Error(name + ' download returned HTTP ' + response.status);
    const bytes = Buffer.from(await response.arrayBuffer());
    if (createHash('sha256').update(bytes).digest('hex') !== digest) throw new Error('Unexpected digest for ' + name);
    await writeFile(join(directory, name), bytes);
  }
}

async function prepare(path) {
  if (!path || !isAbsolute(path)) throw new Error('Pass the absolute vault directory.');
  const vault = await realpath(path);
  if (vault === parse(vault).root || !(await stat(vault)).isDirectory()) throw new Error('Choose a vault directory.');
  const config = join(vault, '.obsidian');
  if (await exists(config)) return 'existing';
  const stage = await mkdtemp(join(vault, '.lifeos-setup-'));
  try {
    for (const plugin of plugins) await installPlugin(stage, plugin);
    await writeFile(join(stage, 'community-plugins.json'), JSON.stringify(plugins.map(({ id }) => id)));
    await writeFile(join(stage, 'workspace.json'), JSON.stringify(initialWorkspace(), null, 2));
    if (await exists(config)) return 'existing';
    try {
      await rename(stage, config);
    } catch (error) {
      if (['EEXIST', 'ENOTEMPTY'].includes(error.code) && (await exists(config))) return 'existing';
      throw error;
    }
    return 'initialized';
  } finally {
    await rm(stage, { recursive: true, force: true });
  }
}

try {
  console.log(await prepare(process.argv[2]));
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
