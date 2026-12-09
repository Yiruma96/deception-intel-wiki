# [事件] Apple Platform Security《Advanced Data Protection for iCloud》与《iCloud security overview》：23类端到端加密防线与社工诱导关闭ADP与盗取28位恢复密钥

* **攻击类型**：云端加密降级诱导与恢复凭据窃取（冒充 Apple 技术支持社工诱导受害者关闭 iCloud 高级数据保护 ADP，或套取 28 位恢复密钥以接管端到端加密云数据）
* **活跃时间与地区**：2022-12（iCloud 高级数据保护功能发布时间及档案追踪基线） · 全球 Apple / iCloud 生态（重点波及高净值个人与企业高管用户） · 定量防线指标：标准数据保护（Standard Data Protection）下默认仅 14 类数据启用端到端加密；开启 ADP 后端到端加密覆盖扩展至 23 类数据（新增 iCloud 云备份、照片、备忘录、iCloud Drive、提醒事项、Safari 书签、Siri 快捷指令、语音备忘录、钱包凭证等，仅 iCloud 邮件、通讯录与日历因全局互操作性保持例外），并要求配置 28 位恢复密钥（Recovery Key）或恢复联系人
* **涉事软件与样本**：
  * 涉及服务与加密组件：iCloud、标准数据保护（Standard Data Protection）、iCloud 高级数据保护（Advanced Data Protection for iCloud, ADP）、CloudKit 服务密钥（CloudKit service keys）、iCloud 硬件安全模块（iCloud HSM）、iCloud 钥匙串保护域（iCloud Keychain protection domain）
  * 涉及核心恢复凭据：28 位恢复密钥（Recovery Key）、账户恢复联系人（Account Recovery Contact）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：端到端加密防线阻断既有凭据的云端解密

* **行为序列与强迫交互**：
  1. 目标用户预先在 Apple 设备上开启了「iCloud 高级数据保护（ADP）」。在标准数据保护模式下，设备生成的 CloudKit 服务密钥会上传并托管于 Apple 数据中心的 iCloud 硬件安全模块（iCloud HSM）中以支持账号恢复，默认仅 14 类数据（如健康数据与 iCloud 钥匙串密码）采用端到端加密。
  2. 一旦开启 ADP，Apple 数据中心 iCloud HSM 中存储的 CloudKit 服务密钥会被即时、永久且不可逆地删除，加密密钥仅保留在用户受信任设备的 iCloud 钥匙串保护域内，从而将端到端加密保护扩至 23 类数据（包括 iCloud 云备份、照片、备忘录等核心隐私数据）；同时系统强制用户预先设置恢复联系人或生成 28 位恢复密钥（若全部丢失，连 Apple 官方亦无法协助恢复）。
  3. 面对这一加密壁垒，攻击者即便已经窃取了受害者的网页端账户凭据，也无法直接从 iCloud 云端解密并读取其照片、备忘录与整机云备份，于是转向社工降级与恢复密钥套取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：假冒 Apple 官方技术支持发起“同步故障排查”话术诱导

* **行为序列与强迫交互**：
  1. 针对开启了 ADP 的高净值或企业用户，诈骗分子冒充 Apple 官方高级技术支持致电受害者，或向其推送伪造的 Apple 支持钓鱼页面。
  2. 攻击者以“账户出现异常导致 iCloud 云同步受阻”为幌子，声称需要临时解除高级保护或核验恢复密钥以恢复正常服务。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗分子冒充 Apple 高级技术支持，以「账户异常同步受阻需临时解除保护」为由，要求受害者在设备系统设置中先关闭 iCloud 高级数据保护（ADP）以排查云同步故障，或将 28 位恢复密钥发送给所谓客服人员进行核验。

#### 阶段 3：端内操作关闭 ADP 降级保护或泄露 28 位恢复密钥

* **行为序列与强迫交互**：
  1. 在假客服步步引导下，受害者面临两条高危操作路径之一：其一是在系统设置中主动关闭 iCloud 高级数据保护（ADP），将云端保护级别退回标准数据保护并重新恢复云端密钥托管；其二是在钓鱼网页表单或聊天窗口中直接交出 28 位恢复密钥。
  2. 上述任一操作完成，均相当于受害者亲手撤销了仅由本地受信任设备独占加密密钥的零知识防线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：结合窃取凭据全量接管并下载 23 类云端隐私数据

* **行为序列与强迫交互**：
  1. 攻击者利用早已窃取的 Apple Account 凭据与受害者交出的 28 位恢复密钥，或借助受害者关闭 ADP 后重新恢复云端解密通道的状态，直接登录并全量接管受害者账号。
  2. 原本受到 23 类端到端加密保护的 iCloud 云备份、照片库、备忘录及 iCloud Drive 等高度敏感数据被攻击者批量解密下载；若攻击者同时篡改恢复设置，由于 ADP 架构下 Apple 本身无法在缺乏凭据或密钥时介入恢复，受害者将面临极高的数据永久失控风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Advanced Data Protection for iCloud - Apple Support](https://support.apple.com/guide/security/advanced-data-protection-for-icloud-sec973254c5f/web)
  * [iCloud security overview - Apple Support](https://support.apple.com/guide/security/icloud-security-overview-secacde2d0da/web)
