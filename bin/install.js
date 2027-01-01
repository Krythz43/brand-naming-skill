#!/usr/bin/env node
'use strict';

// Copies the Brand Naming Skill into a Claude skills folder.
//   npx brand-naming-skill             -> ~/.claude/skills/brand-naming   (every project)
//   npx brand-naming-skill --project   -> ./.claude/skills/brand-naming   (this project only)
//   npx brand-naming-skill --dir <path>

const fs = require('fs');
const os = require('os');
const path = require('path');

const SKILL = 'brand-naming';
const source = path.join(__dirname, '..', SKILL);
const args = process.argv.slice(2);

function stop(message) {
  console.error(message);
  process.exit(1);
}

if (args.includes('--help') || args.includes('-h')) {
  console.log([
    'Install the Brand Naming Skill for Claude.',
    '',
    '  npx brand-naming-skill             install for every project (~/.claude/skills)',
    '  npx brand-naming-skill --project   install for this project only (./.claude/skills)',
    '  npx brand-naming-skill --dir <path>   install into another skills folder',
    '',
    'Running it again updates the skill. Files you added to the folder are left alone.',
  ].join('\n'));
  process.exit(0);
}

let base;
const dirAt = args.indexOf('--dir');
if (dirAt !== -1) {
  base = args[dirAt + 1];
  if (!base || base.startsWith('--')) stop('--dir needs a folder, for example: --dir ~/.claude/skills');
} else if (args.includes('--project')) {
  base = path.join(process.cwd(), '.claude', 'skills');
} else {
  base = path.join(os.homedir(), '.claude', 'skills');
}

if (!fs.existsSync(path.join(source, 'SKILL.md'))) stop(`Cannot find the skill files at ${source}`);

const target = path.join(path.resolve(base), SKILL);
const existed = fs.existsSync(path.join(target, 'SKILL.md'));

// Leave out test cases and Python caches: Claude does not need them to run the skill.
const skip = (file) => {
  const rel = path.relative(source, file);
  return rel.split(path.sep).some((part) => part === 'evals' || part === '__pycache__') || rel.endsWith('.pyc');
};

try {
  fs.mkdirSync(target, { recursive: true });
  fs.cpSync(source, target, { recursive: true, force: true, filter: (file) => !skip(file) });
} catch (error) {
  stop(`Could not write to ${target}: ${error.message}`);
}

console.log(`${existed ? 'Updated' : 'Installed'} the Brand Naming Skill at ${target}`);
console.log('Start a new Claude Code session and ask for a name.');
