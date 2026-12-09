# [事件] OBTS v5 Lock Picking the macOS Keychain深度拆解钥匙串ACL误配置、PartitionID滥用、离线解密与Invisible隐藏条目窃密案

* **攻击类型**：系统凭据窃取与访问控制绕过 · macOS 钥匙串（Keychain）ACL 误配置利用、明文元数据枚举与无弹窗/离线凭据提取
* **活跃时间与地区**：2022-10（Objective by the Sea v5 披露） · 全球 macOS 终端 · 原文结合开源评估工具与真实软件配置实例分析，未披露实际感染量或涉案金额
* **涉事软件与样本**：macOS 钥匙串文件（`~/Library/Keychains/login.keychain-db`、`/Library/Keychains/System.keychain`）、`Keychain Access.app`、Apple Security Framework API、开源测试工具 `LockSmith`（Objective-C Mach-O / Dylib）与 `LockSmithLiteJXA`、`Chainbreaker`；剖析案例涉及 Microsoft Office Ticket Cache、Slack（`Slack.app` 及历史旧版签名兼容风险）、AD 域环境 `computer$` 及 `com.apple.kerberos.kdc`（LKDC）；无完整 SHA-256 哈希归档

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：探测钥匙串结构与未加密元数据暴露面

* **行为序列与强迫交互**：
  1. 研究指出 macOS 默认存在基于文件的系统钥匙串（`System.keychain`，存储 WiFi 密码、系统根证书与私钥等）与用户登录钥匙串（`login.keychain-db`，存储应用/网络密码与用户证书密钥）。
  2. 钥匙串条目由“加密凭据正文”和“未加密属性元数据”两部分构成；尽管缺少用户明文口令时难以直接离线破解加密正文（如 `Chainbreaker` 类离线工具依赖用户开机密码），但任何本地进程均可直接读取未加密的 `General` 扩展属性（如分析发现 Microsoft Office Ticket Cache 在该属性中以未加密二进制 plist 缓存了大量含高权限作用域的 O365 JWT 关联元数据）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：抑制交互弹窗并枚举条目 ACL 与 PartitionID

* **行为序列与强迫交互**：
  1. 为规避调用 `security` 命令行工具带来的高可疑进程告警以及意外弹出的授权提示，评估逻辑通过 Security Framework 原生 API（配合 `SecKeychainSetUserInteractionAllowed` 禁用交互弹窗）静默遍历钥匙串引用与元数据。
  2. 进一步通过 `SecAccessCopyACLList` 提取各条目的访问控制列表（ACL），重点筛选包含导出或通用授权（`ACLAuthorizationExportClear`、`ACLAuthorizationExportWrapped`、`ACLAuthorizationAny`）的条目，并审计其受信任应用列表、`KeychainAccessGroup` 及十六进制编码 plist 形式的 `ACLAuthorizationPartitionID`（包含 `teamid:`、`apple:`、`cdhash:` 签名约束）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用 ACL 误配置、历史版本签名兼容与系统条目缺陷

* **行为序列与强迫交互**：
  1. **宽松 ACL 与平台脚本解释器利用**：当条目配置为信任全部应用且未设置 `PartitionID` 时，任意进程均可直接导出凭据；若 `PartitionID` 仅限定为 `apple:`，由苹果签名的系统二进制（如 `osascript` / JXA）在特定条件下仍可满足签名校验。
  2. **可信应用旧版本降级与代码加载风险**：针对锁定特定 `teamid` 与代码需求字符串的应用条目（如 Slack），尽管新版主程序启用了 Hardened Runtime 阻断动态库注入，但具备相同团队签名与代码需求特征的旧版程序未启用该防护，导致加载旧版程序上下文即可满足 ACL 校验。
  3. **AD 与 LKDC 系统条目异常**：研究揭示加入域的 `computer$` 凭据及控制 VNC/SMB/APFS/远程管理认证的 `com.apple.kerberos.kdc`（LKDC）私钥存在特殊 ACL 行为（`0x101` 属主类型允许 `root` 无弹窗导出；在 `Keychain Access.app` 图形界面切换默认访问选项并保存后，甚至可能导致普通用户也获得无弹窗导出权限）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默导出凭据、隐蔽条目并扩大横向权限

* **行为序列与强迫交互**：
  1. 通过上述途径静默调用凭据或密钥导出接口读取应用令牌、开发者签名证书或 LKDC 密钥材料，后者可用于伪造本地 Kerberos 认证凭据并影响远程服务访问。
  2. 攻击者或评估者还可利用钥匙串条目的 `Invisible` 布尔属性标记植入或篡改后的凭据项，使其在 `Keychain Access.app` 图形界面浏览时对终端用户不可见。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心系统 API 与 ACL 属性机制**：
  * **元数据与 ACL 检查接口**：`SecItemCopyMatching`（通过 `kSecReturnData=False`、`kSecReturnRef=True`、`kSecReturnAttributes` 仅检索引用与明文属性以避免触发解密弹窗）、`SecAccessCopyACLList`（读取 ACL 描述、受信任应用列表、应用组与提示选择器）、`SecKeychainItemCopyContent` 与 `SecItemExport`（凭据与证书密钥导出接口）。
  * **关键属性标记**：`ACLAuthorizationPartitionID` 限制签名团队、Apple 平台签名或特定 CDHash；`General` 属性以明文存储自定义元数据；`Invisible` 属性仅控制图形界面可见性而不影响 API 检索。
* **高阶防御与缓解方向**：
  * **应用加固与凭据隔离**：为所有处理敏感凭据的应用强制启用 Hardened Runtime 与库验证（Library Validation），防止借助未加固旧版本实现签名兼容滥用；严禁将高敏令牌或会话缓存写入未加密的 `General` 属性。
  * **钥匙串 ACL 审计与凭据轮换**：定期排查允许“所有应用”访问或缺失 `PartitionID` 的异常条目及带有 `Invisible` 标志的未知条目，并在主机沦陷后同步重置 LKDC 密钥材料。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lock Picking the macOS Keychain - OBTS v5](https://objectivebythesea.org/v5/talks/OBTS_v5_cThomas.pdf)
