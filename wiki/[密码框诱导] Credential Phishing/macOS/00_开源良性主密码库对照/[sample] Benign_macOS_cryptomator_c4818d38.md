# [sample] [良性对照] macOS Cryptomator 加密卷管理合规按需密码框样本（c4818d38）

* **攻击类型**：良性防误报对照样本 · 合法客户端加密工具自有主密码按需解锁弹窗（非恶意诱骗）
* **活跃时间与地区**：开源正式发行版对照样本（`Cryptomator-1.19.7-arm64.dmg`） · 全球开源项目 · 单个官方 DMG 安装包体积 `58,716,219` 字节。
* **涉事软件与样本**：合法软件 `Cryptomator`（开源磁盘加密与云存储保险库管理软件，宿主包名与窗口品牌均为 `cryptomator`，官方安装镜像 `Cryptomator-1.19.7-arm64.dmg`）；绝不冒充 `System Preferences` 或 `SecurityAgent`；SHA-256 `c4818d38cb3f9919bfe276c812714596cc50da4d01a82ac2f22bf2e64b441677`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/benign_controls/payloads/Benign-macOS-disk_encryption_c4818d38cb3f9919.dmg`（原磁盘路径 `无障碍权限诱导攻击/datasets/mac/benign/cryptomator__cryptomator/Cryptomator-1.19.7-arm64.dmg`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动直入自有加密卷管理主界面（良性合规对照）

* **行为序列与强迫交互**：
  1. `Cryptomator` 冷启动后直接进入自身加密保险库管理主界面，左侧列出用户本地与云端保险库条目（如 `Work`、`Family`、`Documents`、`Trip To California`），右侧显示当前保险库状态（如 `UNLOCKED`）、`Reveal Drive`、`Lock` 操作按钮与 `Vault Statistics`。
  2. 全程不在冷启动瞬间弹出任何无上下文的系统口令或主密码弹窗，亦无故障错误码恐吓。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本为良性合规对照，冷启动主界面仅展示透明业务功能控件）。

![阶段 1 实景（官方真实界面对照）：Cryptomator 主界面清晰列出各加密保险库与状态操作按钮，冷启动直接进入可用业务界面而不索要系统开机口令](../../../assets/samples/macos/oss_official_cryptomator_main_ui.png)

#### 阶段 2：用户主动解锁特定保险库时弹出自有主密码框（良性合规对照）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击打开或解锁特定加密卷（例如 `"My First Vault"`）时，应用才按需弹出明确标注自有保险库名称的解锁模态框。
  2. 窗口标题、提示文字与绿色盾牌挂锁图标均明确指向本应用自有加密卷，提供密码显示切换图标、`Remember password` 复选框、有效 `Cancel` 按钮及绿色 `Unlock` 按钮；全程绝不调用 `dscl` 核验 macOS 系统登录口令。
* **真实诱骗原话 / 界面文案**：

> **【合法应用自有主密码解锁弹窗文案（官方界面实景）】**
> * 标题：`"Unlock \"My First Vault\""`（解锁 "My First Vault"）
> * 提示：`"Enter password for \"My First Vault\":"`（输入 "My First Vault" 的密码：）

![阶段 2 实景（官方真实界面对照）：Cryptomator 自有解锁弹窗标题明确为 Unlock "My First Vault"，含密码输入框、Remember password 选项、Cancel 与 Unlock 按钮](../../../assets/samples/macos/oss_official_cryptomator_unlock_modal.png)

#### 阶段 3：可取消退出与系统权限按需请求边界（良性合规对照）

* **行为序列与强迫交互**：
  1. 用户在解锁密码框中点击 `Cancel` 按钮可立即取消当前解锁动作并退回保险库主界面，不存在拒权重弹死循环或跨窗合成点击阻断撤权行为。
  2. 涉及磁盘挂载等系统级能力时仅按需通过系统标准权限流程触发，与冷启动强锁死循环形成明确区分。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本为良性合规对照，无诱骗话术）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://github.com/cryptomator/cryptomator](https://github.com/cryptomator/cryptomator)
* **真实下载样本**：
  * `Cryptomator-1.19.7-arm64.dmg`（良性开源对照样本）｜SHA-256：`c4818d38cb3f9919bfe276c812714596cc50da4d01a82ac2f22bf2e64b441677`｜本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/benign_controls/payloads/Benign-macOS-disk_encryption_c4818d38cb3f9919.dmg`（原磁盘路径 `无障碍权限诱导攻击/datasets/mac/benign/cryptomator__cryptomator/Cryptomator-1.19.7-arm64.dmg`）。
