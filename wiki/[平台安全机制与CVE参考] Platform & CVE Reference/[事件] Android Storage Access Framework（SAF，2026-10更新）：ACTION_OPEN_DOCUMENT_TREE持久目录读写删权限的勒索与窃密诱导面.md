# [事件] Android Storage Access Framework（SAF，2026-10更新）：ACTION_OPEN_DOCUMENT_TREE持久目录读写删权限的勒索与窃密诱导面

* **攻击类型**：高危权限诱导 · 系统文件选择器（SAF）持久目录授权滥用面（借 `ACTION_OPEN_DOCUMENT_TREE` 绕过传统全盘存储权限声明获取目标目录长期增删改查权）
* **活跃时间与地区**：Android 4.4（API 19）引入 SAF 机制，Android 5.0（API 21）引入 `ACTION_OPEN_DOCUMENT_TREE`；Android Developers 官方文档持续维护至 2026-10 更新 · 全球 Android 设备（覆盖本地内置文档提供方及云盘、外接 USB 等多账户存储根） · 官方机制说明文档，未统计单起事件感染量或涉案金额
* **涉事软件与样本**：涉及 Android 系统机制组件 **Storage Access Framework（SAF）**、文档提供方基类 **`DocumentsProvider`**（含系统内置 `Downloads`、`Images`、`Videos` 提供方，以及云端 `DriveDocProvider`/`CloudDocProvider` 和瞬态外接 `UsbDocProvider`）、系统选择器界面 **System UI Picker**，核心 Intent 动作为 **`ACTION_OPEN_DOCUMENT_TREE`**（目录授权）、`ACTION_OPEN_DOCUMENT` 与 `ACTION_CREATE_DOCUMENT`；无特定恶意样本包名或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：规避传统存储权限声明并构建 SAF 授权入口

* **行为序列与强迫交互**：
  1. 客户端应用无需实现复杂的自定义文件浏览界面，也无需在早期静态清单中直接声明敏感全盘存储权限，仅需集成少量 Intent 调用代码即可接入 Android 4.4+ 引入的 Storage Access Framework（SAF）生态。
  2. 在 Android 5.0（API 21）及以上设备中，应用可调用 `ACTION_OPEN_DOCUMENT_TREE` 发起目录访问请求（亦可结合 `ACTION_OPEN_DOCUMENT` / `ACTION_CREATE_DOCUMENT` 并附带 MIME 类型过滤条件），将授权压力转移给系统标准 UI 交互流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：拉起系统选择器（System UI Picker）枚举本地与云端存储根

* **行为序列与强迫交互**：
  1. 当客户端应用触发 `ACTION_OPEN_DOCUMENT_TREE` 等 SAF Intent 后，系统选择器（Picker）自动查询设备上所有已注册的 `DocumentsProvider`（包含本地 `Downloads`、`Images`、`Videos`，以及多账户云盘或已插入的 USB 存储设备）。
  2. 每个文档提供方以唯一的 `COLUMN_ROOT_ID` 暴露根目录，并以传统树状文件层级组织内容（根目录指向 1 至 N 个文件或 `MIME_TYPE_DIR` 子目录），在系统统一选择器界面中向用户展示可选目录位置（如 `Downloads` 文件夹）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Android Storage Access Framework 控制流示意图（Client App 经 System UI Picker 访问各 DocumentsProvider）](../assets/report_screenshots/p1_perm/developer-android-com-0b970e5dc0_42c9d44a.png)

#### 阶段 3：用户确认目录后授予跨重启持久 URI 读写删权限

* **行为序列与强迫交互**：
  1. 一旦用户在系统选择器界面选定并确认授权目标文件夹（例如 `Downloads` 或其他文档目录），底层存储后端通过唯一且签发后保持不变的 `COLUMN_DOCUMENT_ID` 向客户端应用返回持久化的 URI 授权。
  2. 该 URI 授权支持**跨设备重启长期持久化访问（long-term, persistent access across device reboots）**；根据文档的 `COLUMN_FLAGS` 能力标记（包括 `FLAG_SUPPORTS_WRITE`、`FLAG_SUPPORTS_DELETE`、`FLAG_SUPPORTS_THUMBNAIL`），应用可直接获得该目录及其下文件的读取、新增、编辑、保存与删除能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：持久权限面下的文档窃密与篡改/勒索风险

* **行为序列与强迫交互**：
  1. 区别于仅导入单份文件副本的 `ACTION_GET_CONTENT`，通过 `ACTION_OPEN_DOCUMENT` 与 `ACTION_OPEN_DOCUMENT_TREE` 获得的持久化目录访问权使应用能够长期、直接地操作文档提供方上的原始文件与目录树。
  2. 若恶意工具、窃密软件或勒索软件以功能借口诱导用户在 SAF 系统选择器中完成目录确认，即可在绕过传统存储权限审查的同时，合法批量读取下载目录/文档目录/外接 USB 存储中的高敏文件，或利用 `FLAG_SUPPORTS_WRITE` 与 `FLAG_SUPPORTS_DELETE` 能力实施就地篡改、加密与删除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Open files using the Storage Access Framework - Android Developers](https://developer.android.com/guide/topics/providers/document-provider)
