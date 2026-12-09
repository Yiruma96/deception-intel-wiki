# [sample] [良性对照] macOS KeePassXC 密码库管理合规按需密码框样本（85f0e75e）

* **攻击类型**：良性防误报对照样本 · 合法本地密码管理器自有数据库主密码按需解锁弹窗（非恶意诱骗）
* **活跃时间与地区**：开源正式发行版对照样本（`KeePassXC-2.8.0-1-arm64.dmg`） · 全球开源项目 · 单个官方 DMG 安装包体积 `47,786,914` 字节。
* **涉事软件与样本**：合法软件 `KeePassXC`（开源本地密码数据库管理软件，宿主包名与窗口品牌均为 `keepassxc`，官方安装镜像 `KeePassXC-2.8.0-1-arm64.dmg`）；绝不冒充 `System Preferences` 或 `SecurityAgent`；SHA-256 `85f0e75e258ef513f0fc7f5bf470cad0943b7d7e8191b2171f9898ad32e62b9c`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/benign_controls/payloads/Benign-macOS-password_manager_85f0e75e258ef513.dmg`（原磁盘路径 `无障碍权限诱导攻击/datasets/mac/benign/keepassxreboot__keepassxc/KeePassXC-2.8.0-1-arm64.dmg`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动直入自有密码库管理主界面（良性合规对照）

* **行为序列与强迫交互**：
  1. `KeePassXC` 冷启动后直接进入自身密码库管理主界面，中央显示绿色钥匙盾形图标与欢迎语，提供 `+ Create Database`、`Open Database`、`Import File` 按钮及 `Recent databases` 最近数据库列表（如 `...\keepassxc\share\demo.kdbx`），顶部配备标准菜单栏与搜索框。
  2. 全程不在冷启动瞬间弹出任何无上下文的密码框或系统错误恐吓提示。
* **真实诱骗原话 / 界面文案**：

> **【合法应用主界面欢迎与入口文案（官方界面实景）】**
> * `"Welcome to KeePassXC 2.7.7"`（欢迎使用 KeePassXC 2.7.7）
> * `"Create Database"` / `"Open Database"` / `"Import File"`（创建数据库 / 打开数据库 / 导入文件）

![阶段 1 实景（官方真实界面对照）：KeePassXC 主界面展示绿色盾形图标与 Welcome 欢迎语，提供新建、打开与导入 .kdbx 数据库入口及 Recent databases 列表](../../../assets/samples/macos/oss_official_keepassxc_main_ui.png)

#### 阶段 2：主动打开 `.kdbx` 数据库时弹出自有主密码解锁页（良性合规对照）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击打开或解锁特定 `.kdbx` 数据库文件（如 `demo.kdbx`）时，窗口切换至明确标注 `demo.kdbx [Locked] - KeePassXC` 与 `Unlock KeePassXC Database` 的自有主密码解锁界面，并完整显示目标数据库文件路径。
  2. 界面提供 `Enter Password:` 输入框（带掩码切换图标）、`I have a key file` 密钥文件选项、绿色 `Unlock` 按钮与灰色 `Close` 按钮；密码仅用于解密本地 `.kdbx` 文件，绝不冒充系统设置或窃取 macOS 系统登录口令。
* **真实诱骗原话 / 界面文案**：

> **【合法应用自有数据库主密码解锁界面文案（官方界面实景）】**
> * 标题栏与页头：`"demo.kdbx [Locked] - KeePassXC"` / `"Unlock KeePassXC Database"`（demo.kdbx [已锁定] - KeePassXC / 解锁 KeePassXC 数据库）
> * 表单提示：`"Enter Password:"` / `"I have a key file"`（输入密码： / 我有密钥文件）

![阶段 2 实景（官方真实界面对照）：KeePassXC 解锁数据库窗口清晰标注 Unlock KeePassXC Database 与 demo.kdbx 路径，含密码框、I have a key file 选项及 Unlock 与 Close 按钮](../../../assets/samples/macos/oss_official_keepassxc_unlock_db.png)

#### 阶段 3：可取消退出与系统权限按需请求边界（良性合规对照）

* **行为序列与强迫交互**：
  1. 用户在数据库解锁页点击灰色 `Close` 按钮即可立即退出解锁流程并返回主界面，无拒权重弹死循环，无跨窗合成点击防撤权或系统设置强跳行为。
  2. 任何额外系统权限仅在对应功能触发时按需申请，与恶意冷启动强制锁屏索密形成明确区分。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本为良性合规对照，无诱骗话术）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://github.com/keepassxreboot/keepassxc](https://github.com/keepassxreboot/keepassxc)
* **真实下载样本**：
  * `KeePassXC-2.8.0-1-arm64.dmg`（良性开源对照样本）｜SHA-256：`85f0e75e258ef513f0fc7f5bf470cad0943b7d7e8191b2171f9898ad32e62b9c`｜本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/benign_controls/payloads/Benign-macOS-password_manager_85f0e75e258ef513.dmg`（原磁盘路径 `无障碍权限诱导攻击/datasets/mac/benign/keepassxreboot__keepassxc/KeePassXC-2.8.0-1-arm64.dmg`）。
