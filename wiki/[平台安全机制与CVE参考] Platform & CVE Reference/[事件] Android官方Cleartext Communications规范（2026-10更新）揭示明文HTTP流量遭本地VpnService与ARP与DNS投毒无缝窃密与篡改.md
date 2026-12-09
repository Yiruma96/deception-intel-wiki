# [事件] Android官方Cleartext Communications规范（2026-10更新）揭示明文HTTP流量遭本地VpnService与ARP与DNS投毒无缝窃密与篡改

* **攻击类型**：高危权限诱导与明文通信中间人窃密/篡改（Cleartext Traffic 流量嗅探、ARP/DNS 投毒篡改及本地流量代理劫持）
* **活跃时间与地区**：2026 年 10 月文档更新/追踪 · 全球（Android Developers 安全风险规范，归属 OWASP `MASVS-NETWORK: Network Communication`；原文为平台通用通信安全规范，未披露具体在野发案数、感染量或涉案金额）
* **涉事软件与样本**：允许明文网络通信的 Android 应用、目标 API 为 Android 8.1（API 级别 27）及以下的应用，或未默认禁用明文的第三方 HTTP 客户端库（官方点名 `Ktor` 不太可能默认强制限制明文传输；对比自 Android 9 API 级别 28 起默认强制 HTTPS 的 `URLConnection`、`Cronet` 与 `OkHttp`）；高危配置与协议涉及 `NetworkSecurityConfig.xml`（`cleartextTrafficPermitted="true"` 及调试域名示例 `debug.domain.com`）、HTTP、FTP、自研/手动实现的通信协议，以及易被 Base64 解码的 Basic authentication；攻击面涉及同网段 ARP/DNS 投毒与端侧本地 `VpnService` 流量劫持通道（原文未点名具体在野恶意包名、C2 或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用保留明文传输路径或依赖未强制加密的三方网络库

* **行为序列与强迫交互**：
  1. 受害端运行存在明文网络通信风险的 Android 应用：包括目标平台为 Android 8.1（API 27）及更早版本且未主动禁用明文的旧架构应用、在 `NetworkSecurityConfig.xml` 中误放行明文通信的应用，或选用了不会默认拦截明文 HTTP 的第三方网络库（如官方点名的 `Ktor`）。
  2. 此外，部分应用采用未加密的 FTP 协议进行设备间文件传输、自行设计自定义通信协议、或手动实现 HTTPS 等已知协议而引入会话处理编码漏洞，抑或采用缺乏会话管理机制且易遭 Base64 解码的 Basic authentication 传递凭证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：构建流量监听与中间人位置（本地 `VpnService` 代理或 ARP/DNS 投毒）

* **行为序列与强迫交互**：
  1. 在网络侧，任何处于同一通信路径或公共网络环境的攻击者均可直接监听明文流量，并通过 ARP 投毒（ARP poisoning）或 DNS 投毒（DNS poisoning）将目标应用的通信流量牵引至攻击者控制的中间人节点。
  2. 在端侧诱骗结合场景中，攻击者可利用“免费 VPN / 网络加速”等名义诱导用户授予恶意应用本地 `VpnService` 全机流量代理权限，在不破解 TLS 加密、也无需诱导用户安装系统受信任根证书的情况下，直接处于明文通信链路的监听与篡改位置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：直接嗅探并窃取明文口令、信用卡号与个人私信

* **行为序列与强迫交互**：
  1. 当受害应用通过未加密信道向服务端发送或接收数据时，位于监听位置的攻击者能够完整截获并明文读取传输载荷。
  2. 一旦传输内容包含用户登录密码（例如明文传递或未受保护的 Basic 认证凭证）、信用卡号或个人私信，攻击者即可直接获取上述敏感凭据并用于接管用户账号、实施身份盗窃与金融欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：在线篡改明文响应数据以操控受害应用端侧行为

* **行为序列与强迫交互**：
  1. 官方规范特别警示，**无论应用发送的数据本身是否包含敏感信息，允许明文通信依然构成高危漏洞**：借助 ARP 投毒、DNS 投毒或本地代理，攻击者不仅能窃听，还能实时修改设备与服务端之间交换的明文数据。
  2. 当服务端下发的业务配置、状态响应或外部 URL（例如后端动态下发的链接）以明文返回时，攻击者可直接篡改响应内容，诱导或操控受害应用在端侧执行非预期行为（如跳转异常页面、弹出诱导提示或加载恶意资源）。
  3. 为阻断上述风险，Android 官方要求：通过 `NetworkSecurityConfig.xml` 将全局 `<base-config cleartextTrafficPermitted="false">` 设为默认禁用明文（仅对极少数调试域名按需在 `<domain-config>` 例外放行以防后端返回 URL 导致意外回退）；停用 FTP 并改用 HTTPS 或 SFTP（配合 `Android Keystore` 存储的公钥认证代替口令认证）；采用系统原生或持续维护的三方安全库实现 HTTPS/TLS（推荐支持 `TLSv1.3` 并结合 `OAuth 2.0` 与最小权限访问控制）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Android Developers 官方文档给出的 `NetworkSecurityConfig.xml` 明文禁用基准配置与协议/网络库风险清单：

* **1. `NetworkSecurityConfig.xml` 全局禁用明文并严格限制调试域名例外**
```xml
<?xml version="1.0" encoding="utf-8"?>
<network-security-config>
    <base-config cleartextTrafficPermitted="false">
    <domain-config cleartextTrafficPermitted="true">
        <domain includeSubdomains="true">debug.domain.com</domain>
    </domain-config>
</network-security-config>
```
*(注：上段 XML 片段完整保留自 Android Developers 官方文档原文示例，其作用为阻止因后端等外部来源下发 HTTP URL 而导致应用意外回退至明文通信。)*

* **2. 协议与客户端库安全边界对照**
  * **HTTP 客户端差异**：自 Android 9（API 28）起，`URLConnection`、`Cronet`、`OkHttp` 默认强制启用 HTTPS 并禁用明文；但 `Ktor` 等其他 HTTP 客户端库不太可能自动强制执行该限制，须配合 `NetworkSecurityConfig.xml` 显式约束。
  * **文件交换与自定义协议风险**：`FTP` 缺乏传输加密，应替换为 `HTTPS` 或基于公钥认证（密钥托管于 `Android Keystore`）的 `SFTP`；自行实现协议或手动封装 HTTPS 易引入会话处理错误并丧失安全补丁更新能力。
  * **认证与传输强化**：弃用可被 Base64 解码的 Basic authentication，采用 `OAuth 2.0` 认证与最小权限授权，并优先启用 `TLSv1.3` 与安全密码套件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cleartext communications | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/cleartext-communications)
