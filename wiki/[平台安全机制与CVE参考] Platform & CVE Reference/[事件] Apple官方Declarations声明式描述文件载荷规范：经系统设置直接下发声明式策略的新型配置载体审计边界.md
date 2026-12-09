# [事件] Apple官方Declarations声明式描述文件载荷规范：经系统设置直接下发声明式策略的新型配置载体审计边界

* **攻击类型**：高危权限诱导 · Apple 配置描述文件（`.mobileconfig`）声明式设备管理（DDM）载荷规避与策略下发边界
* **活跃时间与地区**：2026-06 归档（规范支持 iOS 17.0+ / iPadOS 17.0+ / Mac Catalyst 17.0+ / macOS 14.0+ / tvOS 17.0+ / visionOS 1.0+ / watchOS 10.0+） · 全球 · 无具体发案量、感染量或涉案金额披露（属官方设备管理规范边界分析）
* **涉事软件与样本**：Apple 官方配置描述文件载荷 `Declarations`（`PayloadType`: `com.apple.declarations`）；外层描述文件格式 `.mobileconfig`（`PayloadType`: `Configuration`）；支持通道：Device channel（iOS、macOS、tvOS、visionOS、watchOS）、User channel（macOS）、允许手动安装（`Allow manual install`：iOS、macOS、tvOS、visionOS、watchOS）、允许包含多个载荷（`Allow multiple payloads`）；`Requires supervision` / `Requires user-approved MDM` / `Allowed in user enrollment` 均为 `N/A`；无具体恶意样本包名、开发者、C2 或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：传统描述文件静态检测覆盖盲区

* **行为序列与强迫交互**：
  1. 端侧安全软件传统上主要针对 `.mobileconfig` 中的旧式 XML `PayloadType` 键值（如 `com.apple.SystemConfiguration`、`com.apple.security.root`）编写静态识别与告警规则。
  2. 随着 Apple 生态从旧式单一 XML 载荷向声明式设备管理（Declarative Device Management）演进，`Declarations` 载荷（`PayloadType`: `com.apple.declarations`）支持在传统 `.mobileconfig` 外壳内通过 `Declarations` 必填数组（`[data]`）封装多条 Base64 编码的 JSON 声明数据。
  3. 若端侧静态扫描引擎仅解析传统 XML 键值对而忽略 `com.apple.declarations` 内部嵌入的 Base64 JSON 声明，攻击者利用该新型载体下发敏感网络策略、安全限制或高危配置时存在绕过旧版规则检测的演进空间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：描述文件分发与手动安装引导

* **行为序列与强迫交互**：
  1. 根据 Apple 官方文档说明，设备管理服务器（MDM）不能直接下发包含 `com.apple.declarations` 载荷的配置描述文件（设备管理服务端需通过声明式设备管理协议直接下发声明）。
  2. 该描述文件专为终端用户通过「系统设置（Settings app）」手动安装而设计（`Allow manual install` 支持 iOS、macOS、tvOS、visionOS、watchOS），且无需预先注册 MDM（without requiring an MDM enrollment），同时不要求设备处于监管状态（`Requires supervision: N/A`）或经用户批准的 MDM（`Requires user-approved MDM: N/A`）。
  3. 在端侧诱骗场景中，攻击者可构造包含 `com.apple.declarations` 的 `.mobileconfig` 文件并诱导用户手动打开进入系统设置审批流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统设置审批与声明式策略本地落地

* **行为序列与强迫交互**：
  1. 受害者在系统设置中批准安装带有 `com.apple.declarations` 载荷的未知 `.mobileconfig` 描述文件后，系统读取其 `Declarations` 数组中的 Base64 编码 JSON 声明内容。
  2. 依据 Apple 官方约束，当用户手动安装此类描述文件时，设备仅应用允许「本地」注册（`"local"` enrollment）的配置声明（具体是否允许本地注册需逐项核查对应声明配置类型的规范）。
  3. 符合本地注册条件的声明随即直接落地生效，无需传统 MDM 服务器持续在线下发指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧静态解析审计与拦截边界

* **行为序列与强迫交互**：
  1. 为覆盖声明式描述文件演进风险，端侧 `.mobileconfig` 静态解析引擎须同时支持传统 XML 载荷与 `com.apple.declarations` 载荷解析。
  2. 对识别出的 `Declarations` 数组条目，需进一步执行 Base64 解码并提取内部 JSON 声明的 `Type`（如激活声明与具体配置声明）、`Identifier` 与 `Payload` 目标资产，对非企业受控来源的未知声明式配置触发高危预警或拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Apple 官方文档给出的 `Declarations`（`com.apple.declarations`）配置描述文件结构示例，展示了外层 `.mobileconfig` PLIST 封装与内层 `Declarations` 数组中 Base64 编码 JSON 声明的对应关系：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>Declarations</key>
            <array>
                <data>
                ewogICJUeXBlIjogImNvbS5hcHBsZS5hY3RpdmF0aW9u
                LnNpbXBsZSIsCiAgIklkZW50aWZpZXIiOiAiMzJGOUVF
                RkMtQzM5QS00QjI5LUJCRjgtNUM5Q0RBQTIyMDU3IiwK
                ICAiU2VydmVyVG9rZW4iOiAiODhFMjUzQjctNzYyNC00
                QUNGLTg1NTEtMzA4RDgyMUM0Njg0IiwKICAiUGF5bG9h
                ZCI6IHsKICAgICJTdGFuZGFyZENvbmZpZ3VyYXRpb25z
                IjogWwogICAgICAiMDdBMUUxNDgtMkM2Ri00Mzk0LTk4
                RTctNzRFMjA1RTAxQjIwIgogICAgXQogIH0KfQo=
                </data>
                <data>
                ewogICJUeXBlIjogImNvbS5hcHBsZS5jb25maWd1cmF0
                aW9uLm1hbmFnZW1lbnQudGVzdCIsCiAgIklkZW50aWZp
                ZXIiOiAiMDdBMUUxNDgtMkM2Ri00Mzk0LTk4RTctNzRF
                MjA1RTAxQjIwIiwKICAiU2VydmVyVG9rZW4iOiAiRUIy
                N0U5RjctRkZGQi00MUJFLTk4MEMtRThBNUZCODAxMzky
                IiwKICAiUGF5bG9hZCI6IHsKICAgICJFY2hvIjogIkVj
                aG8gdGhpcyBtZXNzYWdlIiwKICAgICJSZXR1cm5TdGF0
                dXMiOiAiSW5zdGFsbGVkIgogIH0KfQo=
                </data>
            </array>
            <key>PayloadDescription</key>
            <string>Configures a set of declarations</string>
            <key>PayloadDisplayName</key>
            <string>Declarations profile</string>
            <key>PayloadIdentifier</key>
            <string>com.apple.declarations.2a3f8721-352d-48c0-a83d-737dc64589ad</string>
            <key>PayloadType</key>
            <string>com.apple.declarations</string>
            <key>PayloadUUID</key>
            <string>5edd1fa1-31ce-43ee-a6dc-8e0bed5e9c20</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Test Declaration</string>
    <key>PayloadIdentifier</key>
    <string>declarations-5959abc0-1135-4d22-8ff0-a170bcceb3c8</string>
    <key>PayloadRemovalDisallowed</key>
    <false/>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>5959abc0-1135-4d22-8ff0-a170bcceb3c8</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Declarations | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/declarations)
