# [事件] Apple官方macOS公证排错与命令行公证流程规范：强绑定Hardened Runtime门槛与黑产滥用被盗开发者账号公证假安装器对抗

* **攻击类型**：高危权限诱导 · 滥用被盗 Apple Developer ID 账号与命令行公证工作流签发合法公证票据以规避 Gatekeeper 拦截的假 DMG/PKG 诱骗
* **活跃时间与地区**：2026 年 6 月整理归档 · 全球（适用平台：macOS） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉及恶意软件即服务（MaaS，如 AMOS 及部分假会议、假 VPN 团伙）、混淆加载器、假冒 DMG/PKG 安装器；涉及官方机制与安全门槛：`Hardened Runtime`、被盗企业或个人 Apple Developer ID 账号、Apple 命令行自动化公证工作流、公证票据（Notarization Ticket）、Gatekeeper、`osascript`；原文未披露具体样本 SHA-256 哈希、TeamID 或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：黑市采购被盗 Developer ID 账号并配置 `Hardened Runtime`

* **行为序列与强迫交互**：
  1. 依据 Apple Developer 官方《Resolving common notarization issues》与《Customizing the notarization workflow》规范，Apple 公证服务强制要求所有提交公证的可执行文件全部启用 `Hardened Runtime`（否则公证系统将直接返回 `"The executable does not have the hardened runtime enabled"` 错误并拒审），同时官方开放命令行自动化公证工作流，以便第三方打包器、插件与非 Xcode 构建产物提交验签。
  2. 在 macOS 黑产供应链中，AMOS 等恶意软件即服务（MaaS）以及假会议、假 VPN 团伙一方面通过黑市采购被盗的企业或个人 Apple Developer ID 账号，另一方面按官方技术门槛为恶意加载器开启 `Hardened Runtime` 以满足公证前置条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借命令行自动化公证工作流批量获票并经恶意广告投递

* **行为序列与强迫交互**：
  1. 攻击者利用 Apple 官方开放的命令行自动化公证工作流，将包裹了混淆加载器的假冒 DMG/PKG 安装器批量提交公证。
  2. 混淆载荷绕过初期静态检测获得合法公证票据并完成装订后，团伙通过搜索引擎恶意广告（Malvertising）精准投放假安装器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：双击已公证假 DMG 绕过 Gatekeeper 阻断并弹出诱导交互

* **行为序列与强迫交互**：
  1. 受害者下载并双击运行携带有效公证票据的假冒 DMG 安装器时，由于满足公证与签名校验，系统不再弹出「无法验证开发者」的 Gatekeeper 硬阻断提示，大幅降低了受害者的防备心理。
  2. 假安装器随即执行内部混淆加载器，在用户交互过程中弹出伪造的系统密码框或 TCC 权限引导界面索取授权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假安装器启动后弹出伪造系统密码框及 TCC 权限引导提示，诱导受害者输入系统密码并放行高危权限。

#### 阶段 4：借助 `osascript` 与钥匙串读取收割凭据并持续对抗吊销

* **行为序列与强迫交互**：
  1. 在受害者于伪造弹窗中交互放行后，恶意程序利用 `osascript` 等本地执行通道及钥匙串（Keychain）读取动作收割系统凭据与敏感资产。
  2. 该批已公证恶意安装器可持续用于投放与窃密，直至 Apple 安全团队排查发现并吊销涉事被盗开发者证书及对应公证票据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Resolving common notarization issues | Apple Developer Documentation](https://developer.apple.com/documentation/security/resolving-common-notarization-issues)
  * [Customizing the notarization workflow | Apple Developer Documentation](https://developer.apple.com/documentation/security/customizing-the-notarization-workflow)
