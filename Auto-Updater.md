# Auto-Updater
## About
The auto-updater serves as a way to dynamically update the mod for clients. The auto-updater checks for updates before opening the title screen. If an update is found, then it prompts the user if they want to download it. 
If the user accepts the update, then it will display a progress bar reflective of the download progress of the jar. It will also show how many megabytes have been downloaded vs how many are left.
## Language
The language file will feature the following values:
```json
{
    "autoUpdater.title": "DeeperDark Auto Updater",
    "autoUpdater.error": "An error occurred:",
    "autoUpdater.update.available.l1": "An update to the mod has been found.",
    "autoUpdater.update.available.l2": "Current version: %s",
    "autoUpdater.update.available.l3": "Latest version: %s",
    "autoUpdater.update.available.l4": "Would you like to update now?",
    "autoUpdater.update.confirm": "Install",
    "autoUpdater.update.decline": "Update Later",
    "autoUpdater.install.splash": "Downloading...",
    "autoUpdater.install.success": "The latest version has been successfully installed!\n\nPlease restart your client to finalize changes.",
    "autoUpdater.install.fail": "Installation failed. Sorry about that!\n\nPlease try and install the latest update manually, or send me a DM.",
    "autoUpdater.install.option.restart": "Restart Now",
    "autoUpdater.install.option.restartLater": "Restart Later (Don't)",
    "autoUpdater.install.option.fail.continue": "Continue to Title Screen",
    "autoUpdater.install.option.fail.exit": "Exit Minecraft"
}
```
## Configuration
There will be a value in the DeeperDark config yaml called `canDenyUpdate`. By default, it will be set to false. When it is set to false, the user cannot deny updates, and the `autoUpdater.update.decline` button will be grayed out. When it is set to true, the user is able to close the screen without updating.

Similarly, there is also the `canRestartLater` boolean, which controls whether or not the `autoUpdater.install.option.restart` button can be pressed.
### Example YAML Section
```yaml
autoUpdater:
    repoURL: "https://github.com/noahjgreer/DeeperDark/releases/latest"
    canDenyUpdate: false
    canRestartLater: false
```
## OS Support
Methods for downloading if the user is using Windows, Linux, or MacOS are all supported. If the file is unable to be installed, it will run the failure event.
## Serverside Handling
If this mod is installed on a server, the auto-updater regimine is completely ignored on the server's initialization phase. It only affects clients who use the mod.