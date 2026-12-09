# [事件] Apple Platform Security《AirDrop security》与《Sending passwords》：近场P2P投毒诱导与凭据仅限联系人边界

* **攻击类型**：近场 P2P 通道权限诱导与侧载载荷投毒（线下社工诱导将 AirDrop 接收范围临时调整为“所有人”以绕过网络网关投递恶意 DMG/脚本/描述文件，并剖析近场密码发送的“仅限联系人”安全边界）
* **活跃时间与地区**：2024-12（档案追踪收录时间，基于 Apple Platform Security 官方安全文档） · 全球线下近场与公共办公环境（会议室、展会、咖啡馆、机场、公共办公区） · 定量架构指标：iCloud 登录时向设备下发 2048 位 RSA 身份凭据并基于关联邮箱/手机号生成 AirDrop 短身份哈希（AirDrop short identity hashes）；连接采用 BLE 发现与 Apple 点对点 Wi-Fi TLS 加密直传；跨用户共享密码群组需 iOS 17 / iPadOS 17 / macOS 14 及以上版本
* **涉事软件与样本**：
  * 涉及系统功能与传输机制：隔空投送（AirDrop）、低功耗蓝牙（BLE）、Apple 点对点 Wi-Fi（Peer-to-Peer Wi-Fi）、TLS 传输加密、iCloud 服务身份认证、2048 位 RSA 身份及短身份哈希、iCloud 钥匙串（iCloud Keychain）、密码自动填充（Password AutoFill）、共享密码群组（Shared Password Groups）、Apple TV BLE 邻近 PIN 码确认、MDM 限制策略
  * 涉及接收模式与投递载体：AirDrop「关闭（Off）」、「仅限联系人（Contacts Only）」与「所有人（Everyone）」模式；近场投毒常用载体 `.dmg` 安装镜像、脚本压缩包、`.command`、`.pkg` 与 `.mobileconfig` 配置描述文件

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：近场社交施压与“临时调成所有人”话术诱导

* **行为序列与强迫交互**：
  1. 在会议室、行业展会、咖啡馆或机场等线下近场环境中，攻击者借助物理邻近关系与受害者建立面对面沟通或临时协作场景。
  2. 攻击者以“文件传不过去”、“快速传一份演讲 PPT”或“发送会议 Wi-Fi 配置”为由，诱导目标 Mac 或 Apple 设备用户将 AirDrop 接收设置从默认的「仅限联系人（Contacts Only）」临时切换为「所有人（Everyone）」（如常见的 10 分钟临时开放窗口）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在近场社交场景中以传输受阻为由，提出「快速传一份演讲 PPT/会议 Wi-Fi 配置」等借口，诱导目标用户将 AirDrop 接收权限临时调成「所有人（10分钟）」。

#### 阶段 2：绕过企业网络边界实施 P2P 离线载荷投送

* **行为序列与强迫交互**：
  1. 根据 Apple《AirDrop security》披露的机制，设备开启 AirDrop 时会基于登录 iCloud 时下发的 2048 位 RSA 身份及 Apple Account 关联邮箱、手机号生成短身份哈希（short identity hashes），通过 BLE 广播发现并经由 Apple 点对点 Wi-Fi TLS 加密直连传输数据，全程无需经过互联网或无线接入点（AP）。
  2. 在「仅限联系人」模式下，接收端设备会比对发送端 BLE 广播的短身份哈希是否匹配本地「通讯录（Contacts）」中的记录，不匹配则不予响应；但当受害者被诱导切换为「所有人」后，接收端即便通讯录无匹配条目也会直接响应并建立点对点 Wi-Fi 连接。
  3. 攻击者由此完全绕过企业邮件网关、Web 代理与路由器流量审计，直接向受害 Mac 投送伪装为会议文档或配置包的恶意 `.dmg` 安装器、脚本压缩包或 `.mobileconfig` 描述文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：基于现场信任点击「接受」并触发本地打开执行

* **行为序列与强迫交互**：
  1. 受害者基于面对面互动建立的社交信任，在设备屏幕弹出 AirDrop 接收确认提示时直接点击「接受」。
  2. 恶意 `.dmg`、脚本压缩包或 `.mobileconfig` 落地下载目录后，受害者随即双击打开，在缺乏网络侧拦截预警的情况下触发假冒软件安装或恶意描述文件配置流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：近场文件投毒收割与凭据共享“仅限联系人”硬边界对比

* **行为序列与强迫交互**：
  1. 在普通文件接收场景中，一旦用户在「所有人」模式下接收并运行恶意安装包或描述文件，攻击者即可完成本地载荷植入或配置篡改。
  2. 而在凭据与通行密钥发送场景中（据 Apple《Sending passwords to other users or Apple devices》），当设备启用 iCloud 与 iCloud 钥匙串时，通过 AirDrop 发送已保存的用户名、密码、网站信息或通行密钥被系统强制锁定在「仅限联系人（Contacts Only）」模式——即便用户将常规 AirDrop 设为「所有人」，发送密码仍要求双方通讯录均存有彼此的 Apple Account 邮箱，且接收端必须弹出提示并经用户显式同意后，凭据才会加密写入接收方的 Password AutoFill 钥匙串，以此阻断陌生近场设备直接套取或强塞凭据（类似地，在「Passwords」App 中使用共享密码群组亦仅面向受信任联系人，向 Apple TV 共享登录凭据则依赖 BLE 广播与同账号自动提示或跨账号近场 PIN 码确认）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AirDrop security - Apple Support](https://support.apple.com/guide/security/airdrop-security-sec2261183f4/web)
  * [Sending passwords to other users or Apple devices - Apple Support](https://support.apple.com/guide/security-pdf/sending-passwords-sec8839a8de2/web)
