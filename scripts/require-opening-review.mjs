#!/usr/bin/env node
// Full render entry points require an explicit human-reviewed opening run for new starters.
// GitHub proves the artifact and revision; passing its ID does not itself certify the craft.
import { pathToFileURL } from 'node:url';
import { loadFilm } from './rehearse.mjs';

export function assertOpeningProof(run, artifacts, { sha, branch, composition, workflowPath = '.github/workflows/render-preview.yml' }) {
  if (run.event !== 'workflow_dispatch' || run.path?.split('@')[0] !== workflowPath || run.conclusion !== 'success') {
    throw Error('Opening review needs a successful Render preview clip workflow run.');
  }
  if (run.head_sha !== sha || run.head_branch !== branch) {
    throw Error('Opening review is stale or from a different branch. Render and review the opening on this exact commit.');
  }
  if (!artifacts.some(a => a.name === `opening-proof-${composition}` && !a.expired && a.size_in_bytes > 0)) {
    throw Error(`Opening proof for ${composition} is missing. Render the first 10–15 seconds, starting at frame 0.`);
  }
}

async function main() {
  const [composition, runId = ''] = process.argv.slice(2);
  if (!composition) throw Error('A composition id is required.');
  const film = await loadFilm(process.cwd(), composition);
  if (!film.openingReview) return;
  if (!/^\d+$/.test(runId)) {
    throw Error('Watch the opening preview at phone size with the owner before a full render. Then supply its GitHub run ID in approved_opening_run.');
  }
  const { GITHUB_REPOSITORY, GITHUB_SHA, GITHUB_REF_NAME, GH_TOKEN } = process.env;
  if (!GITHUB_REPOSITORY || !GITHUB_SHA || !GITHUB_REF_NAME || !GH_TOKEN) throw Error('Opening proof verification must run in GitHub Actions.');
  const root = `https://api.github.com/repos/${GITHUB_REPOSITORY}/actions/runs/${runId}`;
  const read = async url => {
    const response = await fetch(url, { headers: { Authorization: `Bearer ${GH_TOKEN}`, Accept: 'application/vnd.github+json' } });
    if (!response.ok) throw Error(`Unable to verify opening preview ${runId} (GitHub HTTP ${response.status}).`);
    return response.json();
  };
  const [run, { artifacts }] = await Promise.all([read(root), read(`${root}/artifacts?per_page=100`)]);
  assertOpeningProof(run, artifacts, { sha: GITHUB_SHA, branch: GITHUB_REF_NAME, composition });
  console.log(`Opening proof ${runId} verified for ${composition}.`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main().catch(error => {
  console.error(`opening review: ${error.message}`);
  process.exitCode = 1;
});
