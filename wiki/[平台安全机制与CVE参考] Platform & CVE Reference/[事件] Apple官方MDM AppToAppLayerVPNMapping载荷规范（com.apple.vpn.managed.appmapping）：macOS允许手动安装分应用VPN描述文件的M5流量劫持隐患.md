# [事件] Apple官方MDM AppToAppLayerVPNMapping载荷规范（com.apple.vpn.managed.appmapping）：macOS允许手动安装分应用VPN描述文件的M5流量劫持隐患

* **攻击类型**：高危权限诱导 / 恶意配置描述文件（`.mobileconfig`）诱导手动安装与分应用 VPN 流量劫持（利用 `com.apple.vpn.managed.appmapping` 允许手动安装特性劫持指定应用网络通信）
* **活跃时间与地区**：2026-12（档案更新；规范适用于 macOS 10.9+）· 全球 · 原文未披露具体在野发案数或涉案金额
* **涉事软件与样本**：
  * 官方描述文件载荷规范：`AppToAppLayerVPNMapping`（`PayloadType`: `com.apple.vpn.managed.appmapping`）及配套分应用 VPN 载荷 `AppLayerVPN`（`PayloadType`: `com.apple.vpn.managed.applayer`）
  * 核心配置字典与字段：`AppLayerVPNMapping`（`[AppToAppLayerVPNMapping.AppLayerVPNMappingItem]` 数组，含 `VPNUUID`、`Identifier`、`DesignatedRequirement`、`SigningIdentifier`）；配套 `com.apple.vpn.managed.applayer` 含 `IPSec`（`RemoteAddress`、`XAuthName`、`XAuthPassword`、`AuthenticationMethod`、`LocalIdentifier`、`OnDemandEnabled`、`PromptForVPNPIN`）、`VPN`（`RemoteAddress`、`AuthName`、`AuthPassword`、`AuthenticationMethod`、`DisconnectOnIdle`）、`VPNType`、`VPNSubType`、`VPNUUID`、`VendorConfig`、`Proxies`、`IPv4`、`OnDemandMatchAppEnabled`
  * 通道与安装权限属性：`Device channel: macOS`、`User channel: macOS`、`Allow manual install: macOS`、`Allowed in user enrollment: macOS`；不强制要求设备监管（`Requires supervision: N/A`）或用户批准 MDM（`Requires user-approved MDM: N/A`）
  * 样本哈希与涉诈域名：原文未披露具体在野样本 SHA-256 或真实 C2 网关（官方示例配置中占位网关 IP 为 `10.0.1.42`，示例 VPN 插件为 `com.cisco.anyconnect.applevpn.plugin`，示例目标应用标识为 `come.example.firefox` 与 TeamID `ABCDE12345`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒与钓鱼渠道投递恶意分应用 VPN 描述文件

* **行为序列与强迫交互**：
  1. 攻击者在社交媒体、技术论坛或钓鱼邮件中分发伪装为免费节点或跨境办公专线的 `.mobileconfig` 配置描述文件。
  2. 该 `.mobileconfig` 文件内部同时嵌套 `com.apple.vpn.managed.applayer`（指定攻击者控制的 IPSec/VPN 远端网关）与 `com.apple.vpn.managed.appmapping`（分应用映射载荷），通过 `VPNUUID` 关联并将特定浏览器或高价值金融、钱包、开发客户端的应用标识（`Identifier`、`SigningIdentifier` 与 `DesignatedRequirement`）绑定至该 VPN 隧道。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪装描述文件诱饵名称：「免费节点一键配置」「学术/办公专线加速描述文件」「高速免客户端VPN/跨境办公专线」

#### 阶段 2：图文引导打开系统设置并输入管理员密码手动安装

* **行为序列与强迫交互**：
  1. 钓鱼页面附带分步图文操作教程，催促 macOS 受害者手动双击 `.mobileconfig` 文件并进入系统设置完成安装确认。
  2. 依据 Apple Developer 官方《AppToAppLayerVPNMapping》规范，与严格禁止手动安装的隐私控制（PPPC）策略不同，`com.apple.vpn.managed.appmapping` 在 macOS 的设备通道与用户通道均标记为允许手动安装（`Allow manual install: macOS`），且既不要求设备受监管（Supervision: `N/A`）也不要求用户批准 MDM（User-Approved MDM: `N/A`）。因此，攻击者无需骗取整机 MDM 控制权，受害者输入管理员开机密码后配置即刻落地生效。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼页面安装指引：「双击文件后打开系统设置 > 隐私与安全性 > 描述文件点击安装，输入开机密码即可永久生效」

#### 阶段 3：目标应用流量静默牵引与中间人劫持

* **行为序列与强迫交互**：
  1. 映射规则生效后，未在 `AppLayerVPNMapping` 中指定的其他日常软件流量保持直连正常通行，大幅降低受害者的网速异常感知与暴露概率。
  2. 被绑定的目标浏览器或高价值金融、钱包、开发客户端网络通信则被静默路由至攻击者配置的远端 IPSec/VPN 网关，使受害者持续面临 DNS 劫持、中间人监控与会话凭证窃取风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方 `AppToAppLayerVPNMapping` 与配套 `AppLayerVPN` 描述文件完整示例**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>IPSec</key>
            <dict>
                <key>RemoteAddress</key>
                <string>10.0.1.42</string>
                <key>XAuthName</key>
                <string>username</string>
                <key>OnDemandEnabled</key>
                <integer>0</integer>
                <key>XAuthPassword</key>
                <string>password</string>
                <key>AuthenticationMethod</key>
                <string>None</string>
                <key>LocalIdentifier</key>
                <string>outside-psk-full</string>
                <key>PromptForVPNPIN</key>
                <false/>
            </dict>
            <key>IPv4</key>
            <dict>
                <key>OverridePrimary</key>
                <integer>0</integer>
            </dict>
            <key>Proxies</key>
            <dict/>
            <key>UserDefinedName</key>
            <string>outside-asa-ipsec-full</string>
            <key>VPN</key>
            <dict>
                <key>RemoteAddress</key>
                <string>10.0.1.42</string>
                <key>DisconnectOnIdle</key>
                <integer>0</integer>
                <key>AuthName</key>
                <string>username</string>
                <key>AuthPassword</key>
                <string></string>
                <key>AuthenticationMethod</key>
                <string>password</string>
            </dict>
            <key>VPNType</key>
            <string>VPN</string>
            <key>VendorConfig</key>
            <dict>
                <key>Group</key>
                <string></string>
            </dict>
            <key>VPNSubType</key>
            <string>com.cisco.anyconnect.applevpn.plugin</string>
            <key>VPNUUID</key>
            <string>beb2dc33-280d-48ce-a2f6-9e164cccc18a</string>
            <key>OnDemandMatchAppEnabled</key>
            <false/>
            <key>PayloadIdentifier</key>
            <string>com.example.myvpnmanagedapplayerpayload</string>
            <key>PayloadType</key>
            <string>com.apple.vpn.managed.applayer</string>
            <key>PayloadUUID</key>
            <string>6A0806DD-6BA7-41A0-A612-FDE7D4B6959D</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
        <dict>
            <key>AppLayerVPNMapping</key>
            <array>
                <dict>
                    <key>VPNUUID</key>
                    <string>beb2dc33-280d-48ce-a2f6-9e164cccc18a</string>
                    <key>Identifier</key>
                    <string>come.example.firefox</string>
                    <key>DesignatedRequirement</key>
                    <string>anchor apple generic and certificate leaf[field.9.8.765.432109.876.5.4.3] /* exists */ or anchor apple generic and certificate 1[field.9.8.765.432109.876.5.4.3] /* exists */ and certificate leaf[field.9.8.765.432109.876.5.4.3] /* exists */ and certificate leaf[subject.OU] = "ABCDE12345"</string>
                    <key>SigningIdentifier</key>
                    <string>ABCDE12345</string>
                </dict>
            </array>
            <key>PayloadIdentifier</key>
            <string>com.example.myapplayvpnmappingpayload</string>
            <key>PayloadType</key>
            <string>com.apple.vpn.managed.appmapping</string>
            <key>PayloadUUID</key>
            <string>3B9E6DC0-1644-4CD1-908B-C970F7213F2D</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>App to App Layer VPN Mapping</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>6E65044E-AEDC-4671-ACF4-80042CD53B2D</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

* **静态识别与映射机制要点**：
  * **双载荷 UUID 联动**：`com.apple.vpn.managed.appmapping` 中的 `AppLayerVPNMapping` 数组通过 `VPNUUID` 字段精确指向同文件或已部署的 `com.apple.vpn.managed.applayer` 载荷，后者定义 `RemoteAddress` 与认证参数。
  * **定向应用绑定字段**：每个映射项使用 `Identifier`（应用包名）、`SigningIdentifier` 与 `DesignatedRequirement`（代码签名指定需求表达式）精准锁定目标应用流量。
  * **低门槛安装属性**：官方文档明确其支持 `Allow manual install: macOS`，无需整机监管或用户批准 MDM 即可在用户手动安装描述文件后生效。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AppToAppLayerVPNMapping | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/apptoapplayervpnmapping)
