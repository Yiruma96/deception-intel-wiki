# [事件] Black Hat USA深入剖析macOS DEP与MDM信任引导链及滥用ConfigurationProfilesPrivate与私有TCC白名单接管风险

* **攻击类型**：macOS DEP/MDM 信任引导链中间人劫持与私有特权滥用（未钉扎证书的 `InstallApplication` 清单下载劫持 + 恶意 MDM 描述文件/管理信道接管、私有 Entitlements `com.apple.private.tcc.allow` 与 `com.apple.rootless.storage.ConfigurationProfilesPrivate` 权限面剖析）
* **活跃时间与地区**：2018 年 8 月（Black Hat USA 2018 披露 · 影响 macOS 10.13.5 及更早版本，Apple 于 macOS 10.13.6 新增 `InstallEnterpriseApplication` 指令完成修复；MDM 协议覆盖 macOS v10.7+、iOS 4+ 与 Apple TV iOS 7+） · 全球企业与个人受管 macOS 终端
* **涉事软件与样本**：
  * **系统核心框架与守护进程**：`ConfigurationProfiles.framework`、`/System/Library/CoreServices/ManagedClient.app/Contents/MacOS/ManagedClient`、`/usr/libexec/cloudconfigurationd`、`/usr/libexec/mdmclient`、`CertificateService.xpc`、`MDMService.xpc`、`SCEP.framework`、`CommerceCore.framework`、`StoreFoundation.framework`、`/System/Library/PrivateFrameworks/CommerceKit.framework/Versions/A/Resources/storeassetd`、`/System/Library/PrivateFrameworks/CommerceKit.framework/Versions/A/Resources/storedownloadd`、`storelegacy`（XPC 端口 `com.apple.storeagent-xpc`）
  * **关键服务端点与协议域**：`https://iprofiles.apple.com`（`/resource/certificate.cer`、`/session`、`/macProfile`）、`https://mdmenrollment.apple.com`（`/profile`）、`https://api.push.apple.com`（含 `2197` 端口）、`https://identity.apple.com/pushcert`、`https://acc-ipt.apple.com/enroll-service/1.0/...`、`https://api-applecareconnect-ept.apple.com/...`、`https://api-applecareconnect-ept2.apple.com/...`、`api-applecareconnect.apple.com`
  * **描述文件载荷与 MDM 指令**：`.mobileconfig`（`com.apple.security.pem`、`com.apple.mdm`、`com.apple.security.scep`）、`InstallProfile`、`InstallActivationProfile`、`InstallApplication`、`InstallEnterpriseApplication`（含 `ManifestURLPinningCerts` 与 `PinningRevocationCheckRequired`）
  * **高危私有 Entitlements**：`com.apple.private.tcc.allow`（涵盖 `kTCCServiceAddressBook`、`kTCCServiceCalendar`、`kTCCServiceReminders`、`kTCCServiceAppleEvents`）、`com.apple.rootless.storage.ConfigurationProfilesPrivate`、`com.apple.private.configurationprofiles.readwrite`、`com.apple.private.AuthorizationServices`（含 `com.apple.trust-settings.user`、`system.install.apple-software`、`system.install.apple-software.standard-user`、`system.install.software.mdm-provided`）、`com.apple.private.networkextension.configuration-may-skip-prompt`、`com.apple.private.admin.writeconfig`、`com.apple.private.aps-client-cert-access`、`com.apple.private.aps-connection-initiate`、`com.apple.private.launchservices.cansetapplicationstrusted`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备入网激活与 DEP 信任引导链初始化

* **行为序列与强迫交互**：
  1. 在正常或被劫持的企业设备分发场景中，经销商先通过 Apple DEP Reseller API（`Bulk Enroll Devices`）将设备序列号与企业客户绑定；客户在 Apple Business Manager 中将设备指派给指定 MDM 服务端，后者通过 DEP Cloud Service API（`https://mdmenrollment.apple.com/profile`）预置 DEP JSON 配置（含 `url`、`anchor_certs`、`is_mandatory`、`is_mdm_removable` 及用于跳过设置向导项的 `skip_setup_items` 如 `Location`、`Restore`、`AppleID`、`TOS`、`FileVault` 等）。
  2. 用户拆封全新 Mac 或重装系统后首次连接 Wi-Fi 进入 `Setup Assistant`（设置助理）时，系统自动调用 `ConfigurationProfiles.framework` 导出的 `CPFetchActivationRecord` 接口，经由 XPC 接口 `MCTeslaConfigurationFetchInterface` 委托给守护进程 `cloudconfigurationd`（`MCTeslaConfigurationFetcher`）。
  3. `cloudconfigurationd` 按顺序初始化专有识别与加密方案 `Absinthe`（向 `https://iprofiles.apple.com/resource/certificate.cer` 拉取证书，结合 IOKit 获取序列号调用 `NACInit`，向 `https://iprofiles.apple.com/session` 换取会话并完成 `NACKeyEstablishment`），随后使用 `NACSign` 签名并向 `https://iprofiles.apple.com/macProfile` 提交 `{"action": "RequestProfileConfiguration", "sn": "<serial number>"}`，取回包含组织信息与 MDM 引导 URL 的激活记录（Activation Record）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：远程配置界面交互与激活描述文件拉取

* **行为序列与强迫交互**：
  1. 若激活记录表明设备已纳入 DEP，macOS `Setup Assistant` 会向用户展示启用远程管理/远程配置（Enable Remote Configuration）的交互界面；而在非 DEP 场景中，攻击者亦可通过社工诱骗用户手动下载并打开恶意 `.mobileconfig` 描述文件进入系统安装流程。
  2. 用户在 `Setup Assistant` 远程配置提示页点击确认按钮继续后，系统触发 `CPGetActivationProfile`，经 MIG 端点 `mcxSvr_cloudconfiguration` 交由 `ManagedClient.app` 执行。
  3. 设备向激活记录指定的 MDM `url` 发送包含 `UDID`、`SERIAL`、`PRODUCT`、`VERSION`、`LANGUAGE` 等信息的 PKCS#7/CMS 签名 DER 编码 plist（使用内置 `Apple iPhone Device CA` 证书链签名；白皮书指出该 CA 证书已于 2014 年 4 月 16 日过期，但苹果已归档的 OTA 配置文档明确注明评估其签名证书时需忽略有效期 `"WARNING: When device certificates signed “Apple iPhone Device CA” are evaluated their validity dates should be ignored."`，因此系统至今仍沿用），取回 `.mobileconfig` 激活描述文件。
* **真实诱骗原话 / 界面文案**：

> **【Setup Assistant 远程配置确认界面交互文案】**
> * `"Next"`（用户在 Setup Assistant 启用远程配置提示界面点击“下一步”以授权拉取并安装激活描述文件）

#### 阶段 3：描述文件递归安装与高危系统特权建立

* **行为序列与强迫交互**：
  1. 激活描述文件下载完成后，系统调用 `CPInstallActivationProfile`，通过 `MCXToolsInterface` 与 XPC 接口 `XPC_MDM_PrivateProtocol` 将序列化后的 `CPProfile` 对象发送至 `/usr/libexec/mdmclient`，执行 `InstallActivationProfile` 进而调用标准 `InstallProfile` 命令。
  2. `mdmclient` 与 `ManagedClient.app` 通过插件化架构（XPC 服务与 `.profileDomainPlugin`）逐项校验并安装描述文件内的三大载荷：
     - **`com.apple.security.pem`**：静默写入新根证书，建立对管理端私有 CA 的信任。
     - **`com.apple.security.scep`**：交由 `CertificateService.xpc` 与 `SCEP.framework` 通过 SCEP 协议在端侧生成密钥对与 CSR（含 `GetCACert` 与可选的 `Challenge Password` HMAC 校验）并签发设备 TLS 客户端身份证书。
     - **`com.apple.mdm`**：交由 `MDMService.xpc` 递归回调 `mdmclient` 完成 Check-in 协议注册（连接 `CheckInURL` 与 `ServerURL` 并绑定 `AccessRights` 如 `8191` 全权限与 APNs `Topic`）。
  3. 凭借 `mdmclient` 与 `ManagedClient` 二进制文件自身持有的私有 Entitlements——包括绕过通讯录/日历/提醒事项/AppleEvents 隐私弹窗的 `com.apple.private.tcc.allow`、受 SIP 保护配置存储读写权 `com.apple.rootless.storage.ConfigurationProfilesPrivate`、用户级信任设置授权 `com.apple.trust-settings.user` 以及网络扩展免弹窗特权 `com.apple.private.networkextension.configuration-may-skip-prompt`——一旦恶意 MDM 注册完成或合法 MDM 服务端沦陷，管理端即可通过 APNs（`https://api.push.apple.com` 发送含 `PushMagic` 的 JSON 通知）持续唤醒设备执行高危控制指令而无需用户重复审批隐私弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`InstallApplication` 信任断层中间人劫持与开箱即提权

* **行为序列与强迫交互**：
  1. 设备注册完成后进入命令监听循环：MDM 服务器在开箱引导或后续管理期间下发最常用的 `InstallApplication` 命令，携带指向 `.plist` 安装清单的 `ManifestURL`。
  2. 白皮书揭示此处存在跨系统组件的信任模型断层：`mdmclient` 自身支持使用 `ServerURLPinningCertificateUUIDs` 钉扎证书，但处理 `InstallApplication` 时却调用私有框架 `CommerceCore.framework` 中的 `CKMDMProcessManifestAtURL` 函数，将清单解析与下载交由 Mac App Store 基础设施处理。
  3. `CKMDMProcessManifestAtURL` 通过 XPC（`com.apple.storeagent-xpc`）连接 `storelegacy` 的 `_handleMDMMessage` 函数，再路由至 `StoreFoundation.framework` 下的 `storeassetd`（`ISAssetService` 协议的 `processMDMManifestAtURL:options:replyBlock:`）。
  4. `storeassetd` 创建 `MDMManifestCheckOperation` 实例，利用 `ISURLRequest` / `ISURLOperation`（底层基于 `NSURLConnection`）同步下载 `ManifestURL` 清单；在 macOS 10.13.5 及更早版本中，上述 Store 组件并未对 `ManifestURL` 实施任何证书钉扎校验，仅依赖系统常规 TLS 校验，随即将解析出的安装包 URL 交给 `storedownloadd`（`ISDownloadService` 协议的 `performDownload:withOptions:replyBlock:`）完成安装。
  5. 具备网络中间人能力的攻击者（如国家级威胁行为体）可趁全新 Mac 首次接入 Wi-Fi 执行 `Setup Assistant` 期间，对未受钉扎保护的 `ManifestURL` 请求实施劫持并替换为恶意清单与带合法 Developer ID Installer 签名的 `.pkg` 安装包，从而在用户开箱即用时静默获取 `root` 权限接管整机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **MDM 注册配置描述文件核心结构（`.mobileconfig` 三重载荷示例）**：
```xml
<dict>
  <key>PayloadContent</key>
  <dict>
    <key>AccessRights</key>
    <integer>8191</integer>
    <key>CheckInURL</key>
    <string>https://mdm.fleetsmith.cloud/checkin</string>
    <key>CheckInURLPinningCertificateUUIDs</key>
    <array>
      <string>19a8f95c-5e1f-4d87-a4b4-c5e0bdb5cc94</string>
    </array>
    <key>IdentityCertificateUUID</key>
    <string>fd8a6b9e-0fed-406f-9571-8ec98722b713</string>
    <key>ServerURL</key>
    <string>https://mdm.fleetsmith.cloud/commands</string>
    <key>ServerURLPinningCertificateUUIDs</key>
    <array>
      <string>19a8f95c-5e1f-4d87-a4b4-c5e0bdb5cc94</string>
    </array>
    <key>Topic</key>
    <string>com.apple.mgmt.External.d200d2cf-048c-4ca4-882d-a8e9249e3a7f</string>
  </dict>
  <key>PayloadType</key>
  <string>com.apple.mdm</string>
</dict>
```
  （同文件配套下发 `com.apple.security.scep` 客户端证书载荷与 `com.apple.security.pem` 根证书载荷。）

* **MDM 核心系统进程高危私有 Entitlements（`/usr/libexec/mdmclient` 摘录）**：
```xml
<key>com.apple.private.AuthorizationServices</key>
<array>
  <string>com.apple.trust-settings.user</string>
  <string>system.install.apple-software</string>
  <string>system.install.apple-software.standard-user</string>
</array>
<key>com.apple.private.configurationprofiles.readwrite</key>
<true/>
<key>com.apple.private.networkextension.configuration-may-skip-prompt</key>
<true/>
<key>com.apple.private.tcc.allow</key>
<array>
  <string>kTCCServiceAddressBook</string>
  <string>kTCCServiceCalendar</string>
  <string>kTCCServiceReminders</string>
  <string>kTCCServiceAppleEvents</string>
</array>
<key>com.apple.rootless.storage.ConfigurationProfilesPrivate</key>
<true/>
```
  （`ManagedClient` 同样持有 `com.apple.rootless.storage.ConfigurationProfilesPrivate`、`com.apple.private.opendirectoryd.modify_uuid`、`com.apple.private.opendirectoryd.securetoken`、`com.apple.private.security.storage.Safari` 及 `com.apple.private.security.storage.universalaccess`；`storeassetd` 与 `storedownloadd` 持有 `system.install.software.mdm-provided` 授权，后者还持有 `com.apple.private.launchservices.cansetapplicationstrusted`。）

* **底层 XPC 通信协议与 `InstallApplication` 清单处理流**：
  * DEP 激活记录检索：`cloudconfigurationd` 暴露 `@protocol MCTeslaConfigurationFetchInterface`（`fetchConfigurationWithCompletionBlock:`）。
  * 描述文件安装：`mdmclient` 暴露 `@protocol XPC_MDM_PrivateProtocol`（`processRequest:withReply:`）。
  * 应用清单与包下载：`storeassetd` 暴露 `@protocol ISAssetService`（`processMDMManifestAtURL:options:replyBlock:`），`storedownloadd` 暴露 `@protocol ISDownloadService`（`performDownload:withOptions:replyBlock:`）。

* **Apple 修复机制逆向（macOS 10.13.6 `InstallEnterpriseApplication`）**：
  * 新增 `ManifestURLPinningCerts` 与 `PinningRevocationCheckRequired` 字段，对应传递至 `CKMDMProcessManifestAtURL` 的 `_CKMDMManifestOptionPinCertificates` 与 `_CKMDMManifestOptionPinningRevocationCheckRequired`。
  * `storeassetd` 中 `MDMManifestCheckOperation._fetchManifestAtURL` 将锚点证书数组注入 `ISURLOperation`，并在 `willSendRequestForAuthenticationChallenge` 委托中调用 `SecCertificateCreateWithData`、`SecTrustSetAnchorCertificates`、`SecPolicyCreateRevocation` 与 `SecTrustSetPolicies` 强制完成证书钉扎与吊销校验：
```objc
[operation setRequireExtendedValidationCertificate:0x0];
certs = [[self options] objectForKeyedSubscript:_CKMDMManifestOptionPinCertificates];
[operation setAnchorCertificates:certs];
revocation_check = [[self options] objectForKeyedSubscript:_CKMDMManifestOptionPinningRevocationCheckRequired];
[operation setAnchorRevocationCheck:[revocation_check boolValue]];
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [A Deep Dive into macOS MDM and How It Can Be Compromised - Black Hat USA](https://i.blackhat.com/us-18/Thu-August-9/us-18-Endahl-A-Deep-Dive-Into-macOS-MDM-And-How-It-Can-Be-Compromised-wp.pdf)
