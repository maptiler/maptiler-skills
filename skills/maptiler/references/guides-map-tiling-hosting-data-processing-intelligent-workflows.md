# Source: https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/intelligent-workflows/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Manage your tasks | Guides | Map tiling hosting | Data processing"
description: "Manage tiling tasks and workflows efficiently in MapTiler Engine."
---

# Manage your tasks in MapTiler Engine

This page explains what kind of tasks can MapTiler Engine do for you, how to create and manage them, and how to work with a task queue.

Note

Tasks were called **projects** in the previous versions of MapTiler Engine. If you have some saved projects, you can [open them](#open-task) and use just like tasks.

## Start a task

To create map tiles from your data, start by dropping your files on the first screen of MapTiler Engine.

![MapTiler Engine initial page](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/intelligent-workflows/Engine_home.png)

MapTiler Engine detects the format of the uploaded data and walks you through the processing setup:

-   If the input files are _images_, you’ll be [creating tiles from raster data](https://docs.maptiler.com/guides/map-tilling-hosting/data-processing/how-to-create-tiles-from-raster-data/).
-   If the input files are _[vector features](https://docs.maptiler.com/guides/map-tilling-hosting/data-processing/vector-feature/)_, you’ll be [creating tiles from vector data](https://docs.maptiler.com/guides/map-tilling-hosting/data-processing/how-to-create-tiles-from-vector-data/).

If you want to do something else with your data, use the options button on the first screen and select another task:

![MapTiler Engine initial page: Options](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/intelligent-workflows/Engine_home_options.png)

-   **Merge tilesets** allows you to merge raster MBTiles, or replace parts of your tilesets with different data, which is handy if you need to update your existing tileset with new data. See [Merge multiple tilesets](https://docs.maptiler.com/guides/map-tilling-hosting/data-processing/how-to-merge-tilesets-mbtiles/).
    
-   **Upload to cloud** is available as part of creating or merging tilesets, but you can also select it as a separate task if needed. It uploads a single tileset to MapTiler or your private cloud ([Amazon S3](https://docs.maptiler.com/guides/map-tilling-hosting/data-processing/amazon-s3-map-hosting/), Microsoft Azure, Google Cloud Storage).
    

## Manage task queue

When you need to prepare multiple tasks for processing, you can put them in a queue. Simply create a new task while another one is running.

Warning

There’s a limit of **1 task in progress** and **2 tasks in a queue**, ready for processing.

Note that closing MapTiler Engine erases the task queue, so it’s no longer available when you reopen the application. However, you can [save your tasks](#save-task) before you close the app.

![Add a new task to queue](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/intelligent-workflows/task_queue_new.png)

## View task report

To view a detailed report for a specific task, click on its status. Alternatively, go to the task queue and select **Options** > **Task report**.

A report is only available when the task processing is finished.

![View task report](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/intelligent-workflows/task_queue_report.png)

## Save a task

Tasks can have their own unique configuration, different from the [global settings](https://docs.maptiler.com/guides/map-tilling-hosting/data-processing/global-settings/), and can be saved with that configuration during or after processing for later reuse or as a backup.

For example, if you’re processing large data, rendering can take hours. Ideally, keep the process running; if you put your computer to sleep and then wake it up, the task that was in progress will automatically resume. However, if you need to shut the computer down, all running and queued tasks would be cancelled. Here’s how to not lose your prep work:

1.  On _My tasks_ screen, click on **Options** next to your running task.
2.  In the menu, select **Save task to file** to save the task configuration as an .mtp file.
3.  Then select **Cancel task** or just close MapTiler Engine.

![Save and cancel a running task](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/intelligent-workflows/task_queue_save.png)

## Open a saved task

To load a previously saved task:

1.  Open MapTiler Engine and use the three-dot options button on the first screen.
2.  Select **Open saved task** to upload your .mtp file.

![Open a saved task](https://docs.maptiler.com/guides/map-tiling-hosting/data-processing/intelligent-workflows/Engine_home_options_open.png)
