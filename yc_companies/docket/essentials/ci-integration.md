# CI Integration - Docket

**URL:** https://docs.docketqa.com/essentials/ci-integration
**Description:** Integrating Docket runs with CI/CD pipeline

---

### On this page

Setting up your CI/CD with Docket
How the Gated Deployment Process Works
URL Overrides
Override Types
Vercel Preview Example

## CI Integration

#### ​
Setting up your CI/CD with Docket

Make sure you have a Github account (with admin access to repos you’d like to connect)
Make sure you have a Docket account
Make sure you have a Docket API Key
Can’t find one? No worries, e-mail boris@docketqa.com for support!

Add your Docket API key to your Github Org
Open the repo you’d like to connect on Github
Click on Settings > Security > Secrets and variables > Actions
Create a new Repository Secret, name it DOCKET_API_KEY
Log-in to app.docketqa.com and click on CI/CD
You should see a big Connect GitHub button, click it
Follow the installation instructions & select your repo
After you click Install , you should be re-directed back to Docket. Click View Connected Repos . You should now see the connected repo

#### ​
How the Gated Deployment Process Works

Trigger: Your deployment workflow is typically triggered by an event like a tag push (e.g., v1.0.0). This kicks off a Test Suite run on Docket.
QA Status Check: The workflow identifies the specific commit associated with the trigger and polls GitHub for a commit status from Docket QA (e.g., a status with the context ci/docket-qa). When Docket finishes running your test suite, it notifies Github about the pass/fail status of the commit.
Automated Path (QA Passes):
If the Docket QA status for the commit is success, the workflow proceeds to deploy your application automatically.
Manual Override Path (QA Fails or Times Out):
If the Docket QA status is failure, error, or if the check times out before a success status is received:
The workflow will not automatically deploy.
Instead, a manual approval process is initiated which involves creating a GitHub Issue detailing the QA failure and asking for a decision.
Designated approvers (specified in the workflow) can review the situation and comment on the issue (e.g., with /approve or /reject).
If approved, the workflow proceeds with the deployment.
If rejected or if the approval request times out, the deployment is halted, and the workflow job fails.

This ensures quality control via Docket QA while providing the necessary flexibility for authorized manual overrides.

Add .github/workflows/release-pipeline.yml

This is an example workflow for the release step of your CI/CD pipeline. In short, it assigns a pending status to the release commit and kicks off a Docket test run using: your Docket API Key + the test_blueprint_category_id of your test group in docket (this id resembles a grouping of all the QA tests you want to run).

name: Release Pipeline with Docket QA

on:
  release:
    types: [published]
  workflow_dispatch:
    inputs:
      tag_to_qa:
        description: 'Git tag to run QA against (e.g., v1.0.0). Must exist.'
        required: true
        type: string

jobs:
  initiate_docket_qa:
    name: Initiate Docket QA Tests
    runs-on: ubuntu-latest
    permissions:
      contents: read      # To checkout the code/tag
      statuses: write    # To set the initial "pending" commit status

    steps:
      - name: Determine Ref and SHA for QA
        id: qa_commit_details
        run: |
          REF_TO_CHECKOUT=""
          SHA_FOR_STATUS="" # Will be determined after checkout for workflow_dispatch
          TAG_NAME=""

          if [[ "${{ github.event_name }}" == "release" ]]; then
            TAG_NAME="${{ github.ref_name }}"
            REF_TO_CHECKOUT="refs/tags/$TAG_NAME"
            SHA_FOR_STATUS="${{ github.sha }}" # For release events, github.sha is the commit SHA of the tag
            echo "Release event for tag: $TAG_NAME, Ref: $REF_TO_CHECKOUT, SHA: $SHA_FOR_STATUS"
          elif [[ "${{ github.event_name }}" == "workflow_dispatch" ]]; then
            TAG_NAME="${{ github.event.inputs.tag_to_qa }}"
            REF_TO_CHECKOUT="refs/tags/$TAG_NAME"
            echo "Workflow dispatch for tag: $TAG_NAME, Ref: $REF_TO_CHECKOUT. SHA will be resolved after checkout."
            # SHA_FOR_STATUS will be set in the next step after checkout
          else
            echo "::error::Unsupported event: ${{ github.event_name }}"
            exit 1
          fi
          echo "ref_to_checkout=${REF_TO_CHECKOUT}" >> $GITHUB_OUTPUT
          echo "sha_for_status_initial=${SHA_FOR_STATUS}" >> $GITHUB_OUTPUT
          echo "tag_name=${TAG_NAME}" >> $GITHUB_OUTPUT

      - name: Checkout Code for QA
        uses: actions/checkout@v4
        with:
          ref: ${{ steps.qa_commit_details.outputs.ref_to_checkout }}
          fetch-depth: 0 # Ensure tags are fetched

      - name: Resolve SHA for Tag (if not already set)
        id: resolve_sha
        run: |
          FINAL_SHA="${{ steps.qa_commit_details.outputs.sha_for_status_initial }}"
          if [ -z "$FINAL_SHA" ]; then
            # This path is mainly for workflow_dispatch, where SHA is resolved from the checked-out ref
            echo "Resolving SHA from checked-out ref: ${{ steps.qa_commit_details.outputs.ref_to_checkout }}"
            FINAL_SHA=$(git rev-parse HEAD)
            if [ -z "$FINAL_SHA" ]; then
              echo "::error::Could not resolve SHA for ref ${{ steps.qa_commit_details.outputs.ref_to_checkout }} after checkout."
              exit 1
            fi
            echo "Resolved SHA: $FINAL_SHA"
          fi
          echo "sha_for_status=${FINAL_SHA}" >> $GITHUB_OUTPUT

      - name: Set Initial QA Status to Pending
        uses: actions/github-script@v7
        with:
          github-token: ${{ secrets.GITHUB_TOKEN }}
          script: |
            const releaseTag = "${{ steps.qa_commit_details.outputs.tag_name }}";
            const sha = "${{ steps.resolve_sha.outputs.sha_for_status }}";

            if (!sha) {
              core.setFailed("Could not determine commit SHA to set status.");
              return;
            }

            core.info(`Setting 'pending' status for Docket QA on tag: ${releaseTag} (SHA: ${sha})`);

            await github.rest.repos.createCommitStatus({
              owner: context.repo.owner,
              repo: context.repo.repo,
              sha: sha,
              state: 'pending',
              target_url: `https://github.com/${context.repo.owner}/${context.repo.repo}/actions/runs/${context.runId}`, // Link to this workflow run
              description: 'Docket QA tests initiated, awaiting results...',
              context: 'ci/docket-qa' // Must match the context used by the listener and deploy workflow
            });
            core.info("Pending status set successfully.");

      - name: Trigger Docket QA Test
        id: trigger_docket_qa
        uses: signdocket/docket-action@v2 # Assuming this action uses the GITHUB_SHA of the checked-out commit
        with:
          apiKey: ${{ secrets.DOCKET_API_KEY }}
          repositoryFullName: ${{ github.repository }}
          # The docket-action should pick up the correct commit SHA after the checkout step.
          # Ensure the docket_run_completed event payload contains this SHA as 'commitSha'.
          testParameters: |
            {
              "test_blueprint_category_id": "3",
              "test_suite_url_overrides": {
                "3": "https://bing.com"
              },
              "test_url_overrides": {
                "15": "https://staging.docketqa.com"
              }
            }

      - name: QA Process Initiated
        run: |
          echo "Docket QA test process has been initiated for release tag: ${{ steps.qa_commit_details.outputs.tag_name }} (SHA: ${{ steps.resolve_sha.outputs.sha_for_status }})."
          echo "Docket run ID: ${{ steps.trigger_docket_qa.outputs.runId }}"
          echo "Awaiting webhook from Docket server to update commit status via the 'Docket Run Results' workflow."

.github/workflows/docket-results-qa-listener.yml

#### ​
URL Overrides

Override starting URLs for tests during CI/CD runs to test against different environments. This is particularly useful when generating preview links (like Vercel preview deployments) and you want to test against those specific environments instead of your production URLs.

##### ​
Override Types

Test Suite URL Overrides (test_suite_url_overrides): All tests in the suite start from this URL
Test Suite Login URL Overrides (test_suite_account_login_url_overrides): Account belonging to this test suite will use this login URL
Individual Test URL Overrides (test_url_overrides): Override specific tests (takes precedence)

##### ​
Vercel Preview Example

When deploying with Vercel, you might want to test your preview deployment before merging. Here’s how to override entrypoints for tests, test suites, and account login flows:

{
  "test_blueprint_category_id": ["17", "23"],
  "test_suite_url_overrides": {
    "17": "https://myapp-git-feature-branch-team.vercel.app",
    "23": "https://myapp-git-feature-branch-team.vercel.app/dashboard"
  },
  "test_suite_account_login_url_overrides": {
    "17": "https://myapp-git-feature-branch-team.vercel.app/auth/login",
    "23": "https://myapp-git-feature-branch-team.vercel.app/admin/login"
  },
  "test_url_overrides": {
    "167": "https://myapp-git-feature-branch-team.vercel.app/specific-feature",
    "234": "https://myapp-git-feature-branch-team.vercel.app/new-component"
  }
}

Test suite 17: All tests start from preview root, login at /auth/login
Test suite 23: All tests start from preview /dashboard, admin login at /admin/login
Tests 167 and 234: Override suite settings with specific feature URLs
