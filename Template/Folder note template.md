# <% tp.file.title %>

> [!info] Folder Contents
> ```dataview
> LIST
> FROM "<% tp.file.folder() %>"
> WHERE file.path != this.file.path
> ```