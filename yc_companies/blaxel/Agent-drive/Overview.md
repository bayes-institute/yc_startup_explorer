# Agent Drive overview - Documentation

**URL:** https://docs.blaxel.ai/Agent-drive/Overview
**Description:** Agent Drive is a distributed filesystem mountable to multiple sandboxes or agents simultaneously, with concurrent read-write access and built-in replication.

---

### On this page

Use cases
Create a drive
Mount a drive to a sandbox
Mount a subdirectory
Mount a drive as read-only
Access a drive over S3
Find a drive’s S3 endpoint and bucket
Use the AWS CLI
List mounted drives
List all drives
Get drive details
Unmount a drive
Delete a drive
Full example

## Agent Drive overview

### ​
Use cases

Some examples of use cases are:

Passing data or files from one sandbox to another directly, without needing intermediary storage or services
Storing tool call outputs and context histories for use in other agents
Sharing common datasets across agents
Creating a shared filesystem cache of package dependencies to speed up future agent/sandbox deployments

### ​
Create a drive

Learn more about authentication on Blaxel

Create a standalone drive by specifying a unique name and region. You can also optionally specify the display name and labels for the drive.

TypeScript
Python
CLI
import { DriveInstance } from "@blaxel/core";

const drive = await DriveInstance.create({
  name: "my-drive",
  region: "us-was-1",
  displayName: "My Project Drive", // optional; defaults to `name`
  labels: { env: "dev", project: "my-project" }, // optional; labels
});

You can also use createIfNotExists() to retrieve an existing drive or create a new one if it doesn’t exist:

TypeScript
Python
const drive = await DriveInstance.createIfNotExists({
  name: "my-drive",
  region: "us-was-1",
  displayName: "My Project Drive", // optional; defaults to `name`
  labels: { env: "dev", project: "my-project" }, // optional; labels
});

### ​
Mount a drive to a sandbox

Mount a drive to a running sandbox by specifying the driveName, the mountPath (where the drive will appear in the sandbox’s filesystem), and optionally the drivePath (a subdirectory within the drive to mount).

TypeScript
Python
CLI
import { SandboxInstance } from "@blaxel/core";

const sandbox = await SandboxInstance.get("my-sandbox");

await sandbox.drives.mount({
  driveName: "my-drive",
  mountPath: "/mnt/data",
  drivePath: "/",   // optional; defaults to root of the drive
});

Once mounted, any file written to /mnt/data inside the sandbox will be stored on the drive and persist even after the sandbox is deleted.

#### ​
Mount a subdirectory

You can mount a specific subdirectory of a drive rather than its root. This is useful when a single drive contains multiple project directories:

TypeScript
Python
CLI
await sandbox.drives.mount({
  driveName: "my-drive",
  mountPath: "/app/project",
  drivePath: "/projects/alpha",
});

drivePath / drive_path controls the subtree visible to the sandbox. When combined with drive permissions, you can restrict a workload to a specific subfolder of a drive using the path field in a permission rule.

#### ​
Mount a drive as read-only

You can mount a drive in read-only mode:

TypeScript
Python
CLI
await sandbox.drives.mount({
  driveName: "my-drive",
  mountPath: "/mnt/shared",
  readOnly: true,
});

The same drive can be mounted read-write in one sandbox and read-only in others. However, any write attempt to a drive mounted as read-only will fail with a permission error.

When drive permissions are configured with mode: "read", read-only access is enforced both at the FUSE mount level and at the storage server level. The workload’s identity token is validated against the permission rules, preventing unauthorized remounting in read-write mode.

### ​
Access a drive over S3

Every drive also exposes an S3-compatible HTTP endpoint, so you can read and write its contents directly from any S3 client, such as the AWS CLI, boto3, or the AWS SDK for JavaScript, without mounting the drive into a sandbox first.

Requests must use SigV4 signing and path-style addressing (the bucket in the path, not the hostname). Credentials are a service account’s API key: AWS_ACCESS_KEY_ID is the API key’s record ID and AWS_SECRET_ACCESS_KEY is its raw secret value — not the service account’s OAuth client ID/secret pair. Personal API keys and OAuth tokens are not supported for S3 access.

Drive permission rules (labels, path, mode) are not currently enforced for S3 access. A valid service-account API key grants full read-write access to every drive in the workspace over S3, regardless of any drive permissions configured on them. Only issue S3 credentials to service accounts you’re comfortable giving full access to all drives in the workspace; enforcing permission rules over S3 is planned but not yet available.

API keys created before S3 support was added may not work for SigV4 signing and will return InvalidAccessKeyId. If you hit this error, create a new API key for the service account (or rotate the existing one) and use the new credentials.

#### ​
Find a drive’s S3 endpoint and bucket

The endpoint is returned in the drive’s state as s3Url, in the form {endpoint}/{bucket}:

TypeScript
Python
import { DriveInstance } from "@blaxel/core";

const drive = await DriveInstance.get("my-drive");
console.log(drive.state?.s3Url);

The bucket is the last path segment of s3Url; the rest of the URL is the endpoint to pass to your S3 client.

The Blaxel CLI does not currently expose the S3 endpoint via bl drive get. Use the TypeScript or Python SDK to retrieve it until CLI support is added.

#### ​
Use the AWS CLI

Export the service account’s API key as AWS-style credentials, then use standard aws s3 commands with --endpoint-url and --region set to the drive’s endpoint and region:

export AWS_ACCESS_KEY_ID="<api-key-id>"       # the API key's record ID, not the service account's OAuth client ID
export AWS_SECRET_ACCESS_KEY="<api-key-secret>"  # the API key's raw secret value, not the OAuth client secret

aws s3 ls "s3://<bucket>/" \
  --endpoint-url "<endpoint>" \
  --region "<drive-region>"

aws s3 cp ./local.bin "s3://<bucket>/path/local.bin" \
  --endpoint-url "<endpoint>" --region "<drive-region>"
aws s3 cp "s3://<bucket>/path/local.bin" ./local.bin \
  --endpoint-url "<endpoint>" --region "<drive-region>"

The region passed to the S3 client must match the drive’s region, and the endpoint must be called with path-style addressing (the default for most S3 clients when a custom endpoint is set).

### ​
List mounted drives

List all drives currently mounted to a sandbox:

TypeScript
Python
CLI
const mounts = await sandbox.drives.list();
console.log(mounts);

### ​
List all drives

To retrieve all drives in your workspace, use the built-in SDK pagination helper functions.

Pagination is recommended for list operations because retrieving all available resources in a single request is slow and resource-intensive, and therefore does not scale well.

TypeScript
Python
CLI
import { DriveInstance } from "@blaxel/core";

const drives = await DriveInstance.list({ limit: 50 });
for await (const drive of drives) {
  console.log(drive.name);
}

For more information on the SDK pagination helpers, refer to the SDK reference documentation.

Pagination is also available via the Management API list endpoint.

Request the first page:

### ​
Get drive details

Retrieve details about a specific drive:

CLI
bl drive get my-drive

### ​
Unmount a drive

Unmount a drive from a running sandbox by specifying the mount path:

TypeScript
Python
CLI
await sandbox.drives.unmount("/mnt/data");

### ​
Delete a drive

TypeScript
Python
CLI
import { DriveInstance } from "@blaxel/core";

// Class-level
await DriveInstance.delete("my-drive");

// Or instance-level
const drive = await DriveInstance.get("my-drive");
await drive.delete();

Complete code examples demonstrating all operations are available in Blaxel’s GitHub repositories, for TypeScript, for Python, and for Go.

### ​
Full example

The following example creates a drive, creates a sandbox from a custom sandbox image using its image ID, mounts the drive, writes a file to the mounted path, and reads it back:

TypeScript
Python
import { SandboxInstance, DriveInstance } from "@blaxel/core";

// 1. Create a drive
const drive = await DriveInstance.createIfNotExists({
  name: "agent-storage",
  region: "us-was-1",
});

// 2. Create a sandbox
//    Use the image ID of the custom sandbox image
const sandbox = await SandboxInstance.createIfNotExists({
  name: "my-agent-sandbox",
  image: "my-sandbox-image-id",
  memory: 2048,
  region: "us-was-1",
});

// 3. Mount the drive to the sandbox
await sandbox.drives.mount({
  driveName: "agent-storage",
  mountPath: "/mnt/storage",
  drivePath: "/",
});

// 4. Write a file to the mounted drive
await sandbox.fs.write("/mnt/storage/hello.txt", "Hello from the drive!");

// 5. Read it back
const content = await sandbox.fs.read("/mnt/storage/hello.txt");
console.log(content); // "Hello from the drive!"

// 6. List mounted drives
const mounts = await sandbox.drives.list();
console.log(mounts);

Drive permissions
Restrict which sandboxes, agents, or jobs can access a drive.
Sandboxes overview
Learn about sandbox lifecycle and configuration.

### Drive permissions

Restrict which sandboxes, agents, or jobs can access a drive.

### Sandboxes overview

Learn about sandbox lifecycle and configuration.
