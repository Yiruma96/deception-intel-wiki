# [事件] Ultralytics PyPI库遭GitHub Actions工作流注入投毒植入挖矿木马

* **攻击类型**：开源供应链投毒 · CI/CD 工作流注入与隐蔽算力挖矿（初始访问 / 影响）
* **活跃时间与地区**：2024 年 12 月 4 日起 · 全球 AI 开发者与云环境 · Ultralytics 仓库拥有超 3.3 万 GitHub Star，据 Wiz Research 统计覆盖约 10% 的云环境；受污染的 2 个 PyPI 版本（`8.3.41`、`8.3.42`）波及下游 `ComfyUI Impact Pack` 等依赖生态
* **涉事软件与样本**：受投毒 Python 包 `ultralytics`（PyPI 版本 `8.3.41`、`8.3.42`，后续已下架）；下游受影响扩展 `ComfyUI Impact Pack`；涉事 GitHub 账号 `openimbot`（长期活跃账号，疑遭劫持）；受利用工作流 `"Publish Docs"`；被篡改源码文件 `ultralytics/models/yolo/model.py`、`ultralytics/utils/downloads.py`；载荷 `XMRig` 加密货币挖矿程序

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标侦察与恶意 Pull Request 投递

* **行为序列与强迫交互**：
  1. 攻击者瞄准具备高频 CI/CD 流水线（11 个工作流、每小时运行数十次作业）的热门视觉库 `ultralytics`。
  2. 2024 年 12 月 4 日，长期活跃的 GitHub 账号 `openimbot` 向仓库提交了两个异常的草稿 Pull Request，利用类似此前同类仓库暴露的工作流解析缺陷，触发针对 `main` 分支的 `"Publish Docs"` 工作流。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：CI/CD 工作流注入与源码篡改

* **行为序列与强迫交互**：
  1. `"Publish Docs"` 工作流在处理外部 PR 时直接引用未经清洗的源分支名参数（`github.head_ref`），攻击者借助不含空格的畸形分支名在构建环境中触发外部脚本执行。
  2. 攻击者借构建流程将恶意代码写入发布包中的 `v8.3.41/ultralytics/models/yolo/model.py` 与 `v8.3.41/ultralytics/utils/downloads.py`，在高频流水线噪声掩护下未立即被维护者察觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：PyPI 污染版本发布与持续扩散

* **行为序列与强迫交互**：
  1. 携带恶意代码的 `ultralytics` `8.3.41` 版本成功发布至 PyPI；随后发布的缓解版本 `8.3.42` 同样遭到投毒，扩大了及时升级用户的风险面。
  2. 污染范围仅限于 PyPI 托管分发包，未波及早期或本地干净版本，但通过依赖链波及 `ComfyUI Impact Pack` 等上游/下游 AI 工具包及大量云端部署实例。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧安装执行与后台挖矿收割

* **行为序列与强迫交互**：
  1. 开发者或云端训练节点安装受影响的 PyPI 版本并调用相关模型模块时，被篡改的加载与下载函数按宿主机环境拉取并运行 `XMRig` 挖矿程序，持续消耗算力。
  2. 该投毒事件最初由下游依赖项目 `ComfyUI` 社区告警发现，随后 Ultralytics 用户通过 Issue 报告代码差异，受污染版本被紧急撤下。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **工作流注入架构成因**：`"Publish Docs"` 工作流在 `pull_request` 触发上下文中直接将不可信的 `github.head_ref` 当作字符串处理且缺乏输入过滤，使外部提交者得以在无仓库写权限的前提下影响构建产物。
* **包内篡改落点**：恶意逻辑拆分植入两个核心模块——`ultralytics/models/yolo/model.py` 负责触发按主机架构选择并运行挖矿程序，`ultralytics/utils/downloads.py` 负责封装对应的下载与执行例程。
* **防御与加固要点**：禁止在 GitHub Actions 中直接插值不可信 PR 元数据（如分支名、标题）；强化发布流水线隔离与人工审核；对已安装 `8.3.41` 或 `8.3.42` 的主机应立即卸载、恢复至可信基线并排查异常挖矿活动。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Wiz Blog: Ultralytics AI Library Hacked via GitHub for Cryptomining](https://www.wiz.io/blog/ultralytics-ai-library-hacked-via-github-for-cryptomining)
