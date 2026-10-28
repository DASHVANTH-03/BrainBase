> [!note] Links
<%*
const currentFolderPath = tp.file.folder(true);
const currentFolder = app.vault.getAbstractFileByPath(currentFolderPath);
let links = "";

if (currentFolder && currentFolder.children) {
    for (let child of currentFolder.children) {
        if (child.path !== tp.file.path(true)) {
            if (child.extension === "md") {
                // Regular markdown file in the first layer
                links += `> - [[${child.path}|${child.basename}]]\n`;
            } else if (child.children) {
                // It's a subfolder: point directly to the note inside it matching the folder name
                let folderNotePath = `${child.path}/${child.name}.md`;
                links += `> - [[${folderNotePath}|${child.name}]]\n`;
            }
        }
    }
}

tR += links || "> - No files or folders found.";
-%>

