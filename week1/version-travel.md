PS D:\ai-roadmap> git reset --hard 83bcf6b67e499590574cb0798bc7c4e0c1f815ef
HEAD is now at 83bcf6b docs: 添加 week1 第1天笔记
PS D:\ai-roadmap> git checkout -- week1/temp.md
error: pathspec 'week1/temp.md' did not match any file(s) known to git
PS D:\ai-roadmap> git checkout -- week1/temp.md
error: pathspec 'week1/temp.md' did not match any file(s) known to git
PS D:\ai-roadmap> git checkout -- week1/temp.md
PS D:\ai-roadmap> git checkout -- week1/temp.md
PS D:\ai-roadmap> git checkout -- week1/temp.md
PS D:\ai-roadmap> rm week1/temp.md
PS D:\ai-roadmap> git status
On branch master
Changes not staged for commit:
  (use "git add/rm <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        deleted:    week1/temp.md

no changes added to commit (use "git add" and/or "git commit -a")
PS D:\ai-roadmap> git checkout -- week1/temp.md
PS D:\ai-roadmap> git diff
diff --git a/week1/notes.md b/week1/notes.md
index 2511324..44f9bfa 100644
--- a/week1/notes.md
+++ b/week1/notes.md
@@ -2,7 +2,7 @@
 
 # Git 与 GitHub 学习笔记
 
-> 记录 Git 分布式版本控制的核心概念、常用命令，以及 GitHub 上的协作流程。
+> 记录 Git 分布式版本控制的核心概念、常用命令，以及 GitHub 上的协作流程。..
 
 ## 一、Git 核心概念