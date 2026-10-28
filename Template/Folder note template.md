> [!note] Links
<%*
const currentFolder = tp.file.folder(true);
const files = app.vault.getMarkdownFiles();
let links = "";

for (let file of files) {
    if (file.path.startsWith(currentFolder + "/") && file.path !== tp.file.path(true)) {
        links += `> - [[${file.path}|${file.basename}]]\n`;
    }
}

tR += links || "> - No sub-files found.";
-%>


