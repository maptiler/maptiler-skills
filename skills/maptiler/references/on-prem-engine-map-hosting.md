# Source: https://docs.maptiler.com/engine/map-hosting/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Map Hosting"
description: "Hosting options for maps generated using MapTiler Engine."
---

# Map Hosting

## [MapTiler Upload utility](#maptiler-cloud)

The MapTiler Upload utility (introduced in MapTiler Engine 13.2) lets you easily upload tilesets in GeoPackage or MBTiles format directly to your [MapTiler account](https://maptiler.com/cloud/):

```bash
maptiler-upload upload filename.gpkg
```

This command uploads the file (tileset) to the MapTiler account that is associated with your MapTiler Engine license.

If you need to upload the data to another MapTiler account, use the `--token` parameter:

```bash
maptiler-upload --token <your_auth_token> upload filename.gpkg
```

The `--token` value is the [service token](https://docs.maptiler.com/guides/credentials/service-token/) associated with the MapTiler account where you want to upload the tileset to.

## [MapTiler Server](#maptiler-server)

To host MBTiles or GeoPackage from your own infrastructure, we recommend using [MapTiler Server](https://maptiler.com/server/). Upload your maps with a few clicks and display them in your application using [MapTiler SDK](https://www.maptiler.com/sdk-javascript/), MapLibre GL JS, Leaflet, OpenLayers, or CesiumJS. Go to [MapTiler Server documentation](https://docs.maptiler.com/guides/self-hosting/map-server/how-to-add-and-host-data-in-maptiler-server) to learn more.

## [Standard web server](#standard-web-server)

It’s also possible to easily host your maps on a standard hosting, such as an ordinary company web server: Upload the directory with tiles to your web hosting and the layer is automatically available. The maps can be opened in any viewer supporting OGC WMTS standard.

## [Cloud hosting – CloudPush](#cloud-hosting---cloudpush)

CloudPush enables you to upload your map tiles to Amazon S3, Google Cloud Storage, or Microsoft Azure Blob hosting. _Please note that this feature isn’t currently supported on Windows!_

For detailed instructions, there is the [Amazon S3 cloud upload guide](https://www.maptiler.com/how-to/hosting-on-amazon-s3/) that explains how to prepare and upload an MBTiles or GeoPackage file using the MapTiler Engine GUI.

The following examples apply to Amazon S3 storage. To use Google Cloud Storage or Microsoft Azure Blob, replace the `s3` in the commands with `gs` or `az` respectively.

Upload tiles from an MBTiles file to S3:

```bash
maptiler-cloudpush --access_key ACCESS_KEY --secret_key SECRET_KEY s3://bucket_name add filename.mbtiles
```

Warning

Note that the Amazon S3 bucket must already exist, its **Object Ownership** must be set to `ACLs enabled` and **Block Public Access** must be switched off.

List all maps in the CloudPush tile storage:

```bash
maptiler-cloudpush --access_key ACCESS_KEY --secret_key SECRET_KEY s3://bucket_name list
```

Delete a map:

```bash
maptiler-cloudpush --access_key ACCESS_KEY --secret_key SECRET_KEY s3://bucket_name delete filename
```

Delete the whole CloudPush storage:

```bash
maptiler-cloudpush --access_key ACCESS_KEY --secret_key SECRET_KEY s3://bucket_name destroy
```

### [Access credentials](#access-credentials)

The Amazon access and the secure key are available via [IAM service administration](https://portal.aws.amazon.com/gp/aws/developer/account/index.html?action=access-key) interface. The credentials for the Google Cloud Storage are under [Enable interoperable access](https://storage.cloud.google.com/m) in the menu of the service. The Azure Blob Storage requires the **Storage account name** as Access Key and the **Key** from the Microsoft [Azure Portal](https://portal.azure.com/) > Storage Accounts > Access keys.

Instead of providing the access credentials in every command, these can be set as system environment variables.

Example on Windows OS:

```bash
REM for Amazon S3
  set AWS_ACCESS_KEY_ID=[THE_ACCESS_KEY]
  set AWS_SECRET_ACCESS_KEY=[THE_SECRET_KEY]
  REM or for Google Cloud Storage
  set GOOG_ACCESS_KEY_ID=[THE_ACCESS_KEY]
  set GOOG_SECRET_ACCESS_KEY=[THE_SECRET_KEY]
  REM or for Microsoft Azure Storage
  set AZURE_STORAGE_ACCOUNT=[ACCOUNT NAME]
  set AZURE_STORAGE_ACCESS_KEY=[KEY]
```

Example on Linux/macOS:

```bash
# for Amazon S3
  export AWS_ACCESS_KEY_ID=[THE_ACCESS_KEY]
  export AWS_SECRET_ACCESS_KEY=[THE_SECRET_KEY]
  # or for Google Cloud Storage
  export GOOG_ACCESS_KEY_ID=[THE_ACCESS_KEY]
  export GOOG_SECRET_ACCESS_KEY=[THE_SECRET_KEY]
  # or for Microsoft Azure Storage
  export AZURE_STORAGE_ACCOUNT=[ACCOUNT NAME]
  export AZURE_STORAGE_ACCESS_KEY=[KEY]
```

And call the utility without these arguments:

```bash
maptiler-cloudpush s3://bucket_name list
  maptiler-cloudpush s3://bucket_name add filename.mbtiles
  maptiler-cloudpush gs://bucket_name list
  maptiler-cloudpush az://bucket_name list
```

### [Advanced options](#advanced-options)

It is possible to use further options such as:

#### [\-create-bucket](#-create-bucket)

Automatically creates bucket, if not existing

#### [\-no-index-json](#-no-index-json)

Not handling metadata in CloudPush instance index.json

#### [\-raw](#-raw)

Same as –no-index-json

#### [\-basename \[path\]](#-basename-path)

Sets custom basename (default: basename of MBTiles file)

#### [\-private](#-private)

Uploaded objects are private (default: public)

#### [\-emulator](#-emulator)

Enable Azure Storage Emulator API

List of available parameters can be displayed by running `./maptiler-cloudpush` without any parameter.

Example for using custom basename:

```bash
maptiler-cloudpush --basename myfile s3://bucket_name add filename.mbtiles
```

Uploads tiles with URL format `myfile/z/x/y.ext`. Custom basename contains directory separators (slash), for example:

```bash
maptiler-cloudpush --basename year/month/myfile s3://bucket_name add filename.mbtiles
```

Result will have URL in format: `year/month/myfile/z/x/y.ext`.

Region-specific hosting can be set up via environment variable AWS\_BUCKET\_REGION=\[value\] or with parameter -R \[value\].

Example for EU (Ireland) region:

```bash
maptiler-cloudpush -R eu-west-1 s3://bucket_name add filename.mbtiles
```

The list of S3 regions is provided by the utility with `--more-help` argument or visible at [https://docs.aws.amazon.com/general/latest/gr/rande.html#regional-endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#regional-endpoints)

To enable uploading tiles into [Azure Storage Emulator](https://docs.microsoft.com/en-us/azure/storage/common/storage-use-emulator), you need to pass the parameter `--emulator` for each command:

Example for emulator (does not require credentials):

```bash
maptiler-cloudpush --emulator az://bucket_name add filename.mbtiles
```

The Azure Storage uses the API of [the version 2015-02-21](https://docs.microsoft.com/en-us/rest/api/storageservices/version-2015-02-21).
