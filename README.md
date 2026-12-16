# PPT Workflow

[English](README.en.md) · [分镜示例](examples/demo/03-逐页分镜.md) · [MIT](LICENSE)

一个面向演讲者的 Agent Skill。把资料、论点、逐页分镜、讲稿和放映检查保存在同一个项目里，换会话后也能继续做。

## 安装到 Codex

在终端执行以下命令。目标目录已存在时请先保留自己的修改。

```sh
git clone --branch v0.1 https://github.com/lqx7626-create/ppt-workflow.git "$HOME/.codex/skills/ppt-workflow"
```

也可以下载 [v0.1 安装包](https://github.com/lqx7626-create/ppt-workflow/releases/tag/v0.1)，解压到 ~/.codex/skills/，确保目录为 ppt-workflow/SKILL.md。新开会话后输入：

> $ppt-workflow 用我上传的课件准备一次 8 到 9 分钟的课堂演讲。先给我选题与论证方向，确认后再制作 PPT 和讲稿。

需要直接完成时可以省略分步确认。已有项目可指定目录和需要修改的页码。

## 从资料到放映

1. 提取任务要求，区分评分标准与示例偏好。
2. 比较选题，记录证据、出处和适用范围。
3. 确定核心观点，检查论证，保存取舍理由。
4. 编排逐页分镜，分开记录屏幕文字、讲解、动画与时间。
5. 编写讲稿，核实引用，校准时长。
6. 准备素材，检查代表性样稿。
7. 制作页面，安排动画、媒体与备注。
8. 对照[验收方法](references/review.md)检查文件并记录未验证项。

## 独立使用计时工具

在仓库根目录运行，使用 Python 3.9+ 标准库，Windows 可将 python 换成 py。

```sh
python scripts/project.py init my-talk
python scripts/project.py check examples/demo 110 130
```

第一条创建七份兼容 Obsidian 的 Markdown 模板，保留同名已有文件。第二条检查示例，预期为 3 页、120 秒。填写自己的 03-逐页分镜.md 后，将 examples/demo 换成 my-talk。两项数字分别是最短和最长秒数，省略后仅计算时间。页码应连续，最后一列为正整数秒数，单元格内用全角竖线。超出预算时返回非零状态。

**能力边界**　脚本只初始化项目并核算预算。制作 PPTX、插入原生动画、渲染和实播放映依赖 Agent 环境提供的工具。时间预算不代表真人试讲结果。跨平台兼容性尚未全面验证。

代码和原创文档采用 [MIT](LICENSE) 许可。使用自己的资料时请确认图片、音视频和引文的授权范围。
