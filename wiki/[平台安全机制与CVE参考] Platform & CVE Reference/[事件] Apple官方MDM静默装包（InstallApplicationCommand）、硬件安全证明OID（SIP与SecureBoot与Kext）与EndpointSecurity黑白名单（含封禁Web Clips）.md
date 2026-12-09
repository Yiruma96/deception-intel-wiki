# [事件] Apple官方MDM静默装包（InstallApplicationCommand）、硬件安全证明OID（SIP与SecureBoot与Kext）与EndpointSecurity黑白名单（含封禁Web Clips）

* **攻击类型**：高危权限诱导（Permission Inducement） · MDM 静默应用投递原语、macOS 硬件属性证明与 Endpoint Security 二进制黑白名单攻防边界解析
* **活跃时间与地区**：2026-06（档案收录） · 全球 · 覆盖 iOS 5.0+ / iPadOS 5.0+ / Mac Catalyst 5.0+ / macOS 10.9+ / tvOS 10.2+ / visionOS 1.1+ / watchOS 10.0+（硬件证明 OID 需 iOS 16+ / macOS 14+ 及 14.2+；应用与二进制黑白名单配置需 OS 27 受监督设备；未披露具体发案量或涉案金额）
* **涉事软件与样本**：涉及 MDM 命令 `InstallApplicationCommand`（属性 `Command`、`CommandUUID`、`InstallAsManaged`）与 `InstallApplicationResponse`；设备信息查询 `DeviceInformationResponse.QueryResponses`（含 `DevicePropertiesAttestation`、`Apple Enterprise Attestation Root CA`、`ProvisioningUDID`、`SystemIntegrityProtectionEnabled`、`EACSPreflight`、`PINRequiredForDeviceLock`、`PINRequiredForEraseDevice`、`DeviceAttestationNonce` 等）；声明式配置 `AppSettings`（`com.apple.configuration.app.settings`）、`AppManaged`、`AllowedApps` / `DeniedApps`、`AllowedBinaries` / `DeniedBinaries`、`AlwaysAllowManagedApps`；相关代码签名属性与示例标识：`com.apple.Safari.WebApp`（Web Clips）、`com.apple.MobileSMS`、`com.apple.Chess`、`CDHash` 示例 `b7ec1f46a29e16837299bf9e6d8d8ca6c7ed2bb1`（Full `b7ec1f46a29e16837299bf9e6d8d8ca6c7ed2bb1cf4004a8ffce607a4f421398`）、开发签名 OID `1.2.840.113635.100.6.1.12`（无具体恶意样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MDM 入网后的静默应用投递原语（`InstallApplicationCommand`）

* **行为序列与强迫交互**：
  1. 根据 Apple 官方《InstallApplicationCommand》规范，设备管理服务可向受管设备下发 `InstallApplicationCommand`（支持 iOS 5.0+、iPadOS 5.0+、Mac Catalyst 5.0+、macOS 10.9+、tvOS 10.2+、visionOS 1.1+、watchOS 10.0+）以安装第三方应用。命令字典包含两个必需属性：`Command`（`InstallApplicationCommand.Command` 对象）和 `CommandUUID`（命令唯一字符串标识），设备处理完成后回传 `InstallApplicationResponse`。
  2. 在流氓 MDM 诱骗场景中，个人 Mac 或移动设备一旦被伪装的软件签名、测试工具或网络配置引导完成 MDM 注册，恶意服务端即可直接下发 `InstallApplicationCommand`（并可设置 `InstallAsManaged` 为 `true`），绕过常规应用商店或浏览器下载交互界面向终端静默推送第三方恶意或监控应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统降级诱导对抗与硬件级安全证明 OID 校验（`DevicePropertiesAttestation`）

* **行为序列与强迫交互**：
  1. 在面向 macOS 的恶意软件与灰产工具诱骗中，攻击者常诱导用户手动降低系统完整性保护或安全启动基线。传统 MDM 状态查询通过 `DeviceInformationResponse.QueryResponses` 读取 `SystemIntegrityProtectionEnabled`（macOS 10.12+）、`IsSupervised`、`IsAppleSilicon`（macOS 12+）、`PINRequiredForDeviceLock`、`PINRequiredForEraseDevice`（macOS 11+）或 `EACSPreflight`（macOS 13.3+）等布尔/字符串字段。
  2. 自 iOS 16+、iPadOS 16+、tvOS 16+、watchOS 10+、visionOS 1.1+ 与 macOS 14+ 起，Apple 引入硬件属性证明键值 `DevicePropertiesAttestation`（返回由 `Apple Enterprise Attestation Root CA` 签发链锚定的 DER 证书数组，首个证书为包含自定义 OID 的叶证书；若 Apple 证明服务器无法验证某属性，则会留空、省略 OID 或拒绝签发证书）。
  3. 硬件证明叶证书各代际 OID 精准覆盖关键安全状态（其中 User Enrollment 注册类型会省略序列号 `1.2.840.113635.100.8.9.1` 与 UDID `1.2.840.113635.100.8.9.2`）：
     * **iOS 16 / macOS 14 起**：`1.2.840.113635.100.8.9.1`（设备序列号）、`1.2.840.113635.100.8.9.2`（UDID，Mac 上对应 `ProvisioningUDID`）、`1.2.840.113635.100.8.10.2`（sepOS 版本）与 `1.2.840.113635.100.8.11.1`（Freshness code，对应 `DeviceAttestationNonce`）。
     * **iOS 17.2 / macOS 14.2 起**：`1.2.840.113635.100.8.9.4`（Software Update Device ID，用于匹配 `https://gdmf.apple.com/v2/pmv`）、`1.2.840.113635.100.8.10.1`（iOS/iPadOS/tvOS OS Version）与 `1.2.840.113635.100.8.10.3`（LLB 低级引导固件版本）。
     * **macOS 14.2 专属系统完整度硬件证明 OID**：
       * `1.2.840.113635.100.8.13.1`：System Integrity Protection（SIP）状态，`0` 表示已启用，`1` 表示已禁用；
       * `1.2.840.113635.100.8.13.2`：Secure Boot（LocalPolicy）安全启动策略状态，取值为 `Full Security`、`Reduced Security` 或 `Permissive Security`；
       * `1.2.840.113635.100.8.13.3`：第三方内核扩展（Kext）允许状态，`0` 表示不允许，其余值表示允许部分第三方 Kext。
  4. 借助上述硬件级密码学证明，零信任与企业管控端可立即识别被社工诱骗降级 SIP、LocalPolicy 或放开第三方 Kext 的 macOS 终端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Endpoint Security 二进制黑白名单与钓鱼 Web Clips 封禁（`AppSettings`）

* **行为序列与强迫交互**：
  1. 在运行 iOS 27、iPadOS 27、macOS 27、tvOS 27 或 visionOS 27 的受监督（supervised）设备上，管理员可通过声明式配置 `AppSettings`（`com.apple.configuration.app.settings`）精确管控允许或禁止运行的应用与二进制文件：iOS/iPadOS/tvOS/visionOS 使用 `AllowedApps` 与 `DeniedApps`，macOS 使用 `AllowedBinaries` 与 `DeniedBinaries`。
  2. 在 macOS 上，该策略由 **Endpoint Security 客户端** 执行，覆盖独立二进制文件及 App Bundle 内嵌二进制文件，支持基于五项代码签名属性构建规则：`CDHash`（针对不同硬件架构切片）、`PathPrefix`、`SigningID`、`SigningState`（可选 `All`、`TestFlight`、`DeveloperID`、`Enterprise`、`AppStore`、`Apple`）与 `TeamID`（Apple 平台二进制使用 `*APPLE*`）。
  3. 系统明确排除非可信签名：未签名、ad-hoc 签名（`Signature=adhoc`）以及包含开发签名证书 OID `1.2.840.113635.100.6.1.12` 的二进制均会被设备拒绝或无法匹配 `All`。
  4. 策略合并执行严格边界：多组 `AllowedBinaries` 取交集（`set-intersection`），多组 `DeniedBinaries` 取并集（`set-union`）；允许与拒绝规则并存时按拒绝优先模式运行。在拒绝模式下，不仅阻止目标启动，还会直接退出正在运行的匹配进程；同时可通过将 `DeniedBinaries` 中的 `SigningID` 设为 `com.apple.Safari.WebApp` 一键封杀基于 Safari Web Clips 的钓鱼入口。
  5. 当 Endpoint Security 客户端阻止某二进制文件执行时，系统会向用户弹出提示框，告知用户其所属组织已阻止该二进制文件的使用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Apple 官方《Allowing and denying apps and binaries》文档中披露的二进制代码签名提取指令、签名证书 OID 映射规则与 `com.apple.configuration.app.settings` 策略配置代码：

#### 1. 提取多架构切片与代码签名属性（`lipo` + `codesign`）
```text
% lipo -archs /System/Applications/Chess.app/Contents/MacOS/Chess
arm64e

% codesign -dvvv --arch arm64e /System/Applications/Chess.app 
Executable=/System/Applications/Chess.app/Contents/MacOS/Chess # PathPrefix — for example, /System/Applications
Identifier=com.apple.Chess # SigningID
Format=app bundle with Mach-O thin (arm64e)
CodeDirectory v=20400 size=1512 flags=0x0(none) hashes=37+7 location=embedded
Platform identifier=26
Hash type=sha256 size=32
CandidateCDHash sha256=b7ec1f46a29e16837299bf9e6d8d8ca6c7ed2bb1
CandidateCDHashFull sha256=b7ec1f46a29e16837299bf9e6d8d8ca6c7ed2bb1cf4004a8ffce607a4f421398
Hash choices=sha256
CMSDigest=b7ec1f46a29e16837299bf9e6d8d8ca6c7ed2bb1cf4004a8ffce607a4f421398
CMSDigestType=2
CDHash=b7ec1f46a29e16837299bf9e6d8d8ca6c7ed2bb1 # CDHash
Signature size=4567
Authority=macOS Software Signing # SigningState
Authority=Apple Code Signing Certification Authority
Authority=Apple Root CA
Signed Time=25. Jun 2026 at 12:26:52
Info.plist entries=35
TeamIdentifier=not set # TeamID
Sealed Resources version=2 rules=2 files=0
Internal requirements count=1 size=64
Total signatures=1
Chosen signature=1
```

#### 2. 提取证书链 OID 鉴别签名状态（`SigningState`）
```bash
codesign -d --extract-certificates=/tmp/c /Applications/Example.app 2>/dev/null && \
  openssl x509 -inform DER -in /tmp/c0 -noout -text | \
  grep -oE '1\.2\.840\.113635\.100\.6\.1\.[0-9.]+'
```
* **OID 映射关系**：`1.2.840.113635.100.6.1.9` → `AppStore`；`1.2.840.113635.100.6.1.13` → `DeveloperID`；`1.2.840.113635.100.6.1.25.1` → `TestFlight`；`1.2.840.113635.100.6.1.4` → `Enterprise`；`1.2.840.113635.100.6.1.12` → 开发签名（设备直接拒绝）。

#### 3. 封禁或放行 Safari Web Clips 规则片段
```json
"DeniedBinaries": [
    {
        "SigningID": "com.apple.Safari.WebApp"
    }
]
```
```json
"AllowedBinaries": [
    {
        "TeamID": "*APPLE*",
        "SigningID": "com.apple.Safari.WebApp"
    }
]
```

#### 4. `com.apple.configuration.app.settings` 完整组合配置示例
* 按 `SigningID` 封禁特定应用：
```json
{
    "Type": "com.apple.configuration.app.settings",
    "Identifier": "AF389B6F-5784-4DB6-BEFF-EA6D689BD4B0",
    "ServerToken": "A5CA3371-559E-44B4-B9ED-A0A7DFEC193A",
    "Payload": {
        "Allowed": {
            "DeniedBinaries": [
                {
                    "SigningID": "com.apple.MobileSMS"
                }
            ]
        }
    }
}
```
* 按 `CDHash` 精确封禁特定版本二进制：
```json
{
    "Type": "com.apple.configuration.app.settings",
    "Identifier": "E2AA937B-12FB-44D4-88C0-FC109AABC395",
    "ServerToken": "A5CA3371-559E-44B4-B9ED-A0A7DFEC193A",
    "Payload": {
        "Allowed": {
            "DeniedBinaries": [
                {
                    "CDHash": "b7ec1f46a29e16837299bf9e6d8d8ca6c7ed2bb1"
                }
            ]
        }
    }
}
```
* 白名单模式（仅允许指定 `TeamID`+`SigningID` 与 Apple 二进制）并叠加排除项：
```json
{
    "Type": "com.apple.configuration.app.settings",
    "Identifier": "B94249B4-C9A1-446E-AFF7-F7C05AF730D6",
    "ServerToken": "A5CA3371-559E-44B4-B9ED-A0A7DFEC193A",
    "Payload": {
        "Allowed": {
            "AllowedBinaries": [
                {
                    "TeamID": "XXXXXXXXXX",
                    "SigningID": "com.example.app"
                },
                {
                    "TeamID": "*APPLE*"
                }
            ],
            "DeniedBinaries": [
                {
                    "SigningID": "com.apple.MobileSMS"
                }
            ]
        }
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [InstallApplicationCommand | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/installapplicationcommand)
  * [DeviceInformationResponse.QueryResponses | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/deviceinformationresponse/queryresponses-data.dictionary)
  * [Allowing and denying apps and binaries | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/allowing-and-denying-apps-and-binaries)
