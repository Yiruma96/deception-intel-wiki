# [事件] Apple官方NetworkProxyConfiguration（com.apple.SystemConfiguration）规范揭示支持手动安装的.mobileconfig静默接管macOS全局HTTP代理面

* **攻击类型**：高危权限诱导 / macOS 无二进制配置描述文件（`.mobileconfig`）手动安装接管全局 HTTP/HTTPS 代理
* **活跃时间与地区**：2026-06（档案梳理；规范适用 macOS 10.7+） · 全球（macOS 平台通用机制） · 官方规范未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：
  * **配置文件载体与 Payload**：`.mobileconfig` 配置描述文件；`NetworkProxyConfiguration`（`PayloadType`: `com.apple.SystemConfiguration`）
  * **关键配置键与权限属性**：`Allow manual install: macOS`（不要求设备监督 Supervision 或 User-Approved MDM）；`HTTPEnable=1`、`HTTPProxy`、`HTTPPort`；常叠加捆绑 `CertificateRoot` 根证书载荷
  * **常见伪装载体（原有档案归档）**：在野钓鱼与灰产常将其伪装为“免费加速器”“免费跨境加速”“校园网配置”“公共 Wi-Fi 安全配置文件”或“企业办公接入”描述文件；官方规范未披露具体恶意域名、代理 IP 或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造无二进制全局代理描述文件

* **行为序列与强迫交互**：
  1. 攻击者依据 Apple Developer 官方设备管理规范《NetworkProxyConfiguration》（`PayloadType: com.apple.SystemConfiguration`，支持 macOS 10.7+），构造设备通道代理配置 `.mobileconfig` XML 描述文件。
  2. 在 XML 配置中设置 `HTTPEnable=1`，并将 `HTTPProxy` 与 `HTTPPort` 指向攻击者控制的远程代理中继服务器；为实现对加密流量的中间人解密，攻击者常同时在描述文件中捆绑 `CertificateRoot` 根证书载荷。整套载荷不包含任何可执行二进制木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪装网络配置描述文件诱导下载与打开

* **行为序列与强迫交互**：
  1. 攻击者通过钓鱼网站或灰产推广渠道，将该 `.mobileconfig` 文件伪装为“免费加速器”“免费跨境加速”“校园网配置”“公共 Wi-Fi 安全配置文件”或“企业办公接入”配置文件。
  2. 诱导个人 macOS 用户下载该描述文件并双击打开，触发系统设置中的描述文件安装流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者将恶意 `.mobileconfig` 描述文件伪装为免费加速器、免费跨境加速、校园网配置、公共 Wi-Fi 安全配置文件或企业办公接入配置，诱导个人 Mac 用户下载并双击打开（依据原有档案归档转述；官方规范网页未披露在野逐字话术）。

#### 阶段 3：绕过 MDM 门槛通过手动安装完成生效

* **行为序列与强迫交互**：
  1. 根据 Apple 官方《NetworkProxyConfiguration》规范标注的 `Allow manual install: macOS` 策略，该设备通道代理配置支持直接在 macOS 上由用户手动安装，不要求设备已受 Supervision（监管）或已注册 User-Approved MDM。
  2. 受害者在系统设置“描述文件”界面中输入本地管理员口令完成确认后，恶意全局 HTTP 代理配置与附带根证书即一键生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全机流量静默改道与 HTTPS 凭据窃听

* **行为序列与强迫交互**：
  1. 配置生效后，受害者 Mac 上的浏览器及各类网络客户端的 HTTP/HTTPS 流量被静默改道至攻击者控制的 `HTTPProxy` 中继节点。
  2. 叠加预先诱导安装的 `CertificateRoot` 根证书后，攻击者无需向终端落地任何二进制木马程序，即可全程截获受害者的明文请求与 HTTPS 加密会话凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NetworkProxyConfiguration (com.apple.SystemConfiguration) | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/networkproxyconfiguration)
