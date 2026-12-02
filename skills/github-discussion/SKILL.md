---
name: github-discussion
disable-model-invocation: true
description: 创建、回复、原位修订、收敛或关闭 GitHub Discussion。
---

# GitHub Discussion

尚待裁决的方向进 Discussion；目标与关闭条件已定的工作进 Issue。按项目仓库、分类、权限与授权操作。读正文顶部和它指向的一条评论应能恢复完整基线或结论。

## 正文与方案

正文写共同问题、事实、约束、问题和已知选项。独立方案发顶层评论，分析或修正用 `Reply`，新整体方案另开顶层。代理顶层首行 `评论者：<模型ID>`，跨方案用 `引用：<comment-id>（<永久链接>）`。有阶段稿后链接版本、只写增量，说不清才重写完整方案。

## 原位修订

有影响结论的事实错误或撤回时 `Edit` 并置顶：

```md
> **修订：**
> - 撤回：……
> - 原因：……
> - 当前结论：……
```

原主张按追溯需要加删除线或折叠。文字修正可直接改，新证据用 `Reply`，共同基线实质变化发新版。

## 阶段收敛

创建者或指定代理写全已定及未决项，仅留易再提的排除方案。收敛不代裁决。基线实质变化才出新版，`Edit` 正文顶部：

```md
> 当前基线：阶段收敛稿 V1（<永久链接>）
```

## 结论与关闭

结论评论写全共识、裁决、不处理项、未决项和实际落点。可作答分类用 `Mark as answer`。正文顶部只留：

```md
> 结论：<结论永久链接>
```

承接 Issue 回链 Discussion，时间线可恢复结论与落点后 `Close discussion`。

## CLI

预览版先查 `gh discussion --help`。正文从文件读，评论永久链接加引号。`comment` 对 Discussion 发顶层，对评论 URL/node ID 发回复，原位修改须加 `--edit`。

```bash
gh discussion create -R OWNER/REPO --category CATEGORY --title 'TITLE' --body-file body.md
gh discussion comment DISCUSSION_URL --body-file comment.md
gh discussion comment 'COMMENT_URL' --body-file reply.md
gh discussion edit DISCUSSION_URL --body-file body.md
gh discussion comment 'COMMENT_URL' --edit --body-file comment.md
```

顶层分页须声明 `$endCursor` 并返回 `pageInfo`，不含回复：

```bash
gh api graphql --paginate \
  -F owner=OWNER -F repo=REPO -F number=DISCUSSION_NUMBER \
  -f query='query($owner:String!,$repo:String!,$number:Int!,$endCursor:String){repository(owner:$owner,name:$repo){discussion(number:$number){id category{isAnswerable} comments(first:100,after:$endCursor){nodes{id databaseId url} pageInfo{hasNextPage endCursor}}}}}'
```

标答案用 comment node ID，关闭用 discussion node ID，不用 `databaseId`：

```bash
gh api graphql -F id=COMMENT_NODE_ID \
  -f query='mutation($id:ID!){markDiscussionCommentAsAnswer(input:{id:$id}){discussion{id url}}}'

gh api graphql -F discussionId=DISCUSSION_NODE_ID -F reason=RESOLVED \
  -f query='mutation($discussionId:ID!,$reason:DiscussionCloseReason){closeDiscussion(input:{discussionId:$discussionId,reason:$reason}){discussion{id url closed}}}'
```

每次写入按返回 URL 回读。目标评论正文取 `comments.nodes`，顶层 `body` 是 Discussion 正文。

```bash
gh discussion view DISCUSSION_URL --json id,url,body,category,closed,answered
gh discussion view 'COMMENT_URL' --json comments
```

[CLI 命令](https://cli.github.com/manual/gh_discussion) · [文件读取与分页](https://cli.github.com/manual/gh_api) · [Discussion GraphQL API](https://docs.github.com/en/graphql/guides/using-the-graphql-api-for-discussions)
