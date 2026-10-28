> [!info] Folder Contents
> ```dataview
> LIST
> FROM ""
> WHERE startswith(file.path, this.file.folder + "/") AND file.path != this.file.path
> SORT file.folder ASC, file.name ASC
> ```



> [!note] Links<%*
const currentFolder = tp.file.folder(true);
const files = app.vault.getMarkdownFiles();
let links = "";

for (let file of files) {
    if (file.path.startsWith(currentFolder + "/") && file.path !== tp.file.path(true)) {
        links += `- [[${file.basename}]]\n`;
    }
}
tR += links || "- *No files found.*";
-%>


