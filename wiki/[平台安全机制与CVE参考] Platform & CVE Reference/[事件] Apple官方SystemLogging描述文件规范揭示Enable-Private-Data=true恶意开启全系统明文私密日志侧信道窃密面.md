# [事件] Apple官方SystemLogging描述文件规范揭示Enable-Private-Data=true恶意开启全系统明文私密日志侧信道窃密面

* **攻击类型**：高危权限诱导 · Apple 配置描述文件恶意开启全系统明文私密日志侧信道（`SystemLogging` 载荷滥用）
* **活跃时间与地区**：macOS 10.12+（及原有档案关联分析涉及的 macOS / iOS 描述文件场景） · 全球 · 依据 Apple Developer 官方设备管理文档规范披露（具体发案数与感染量原文未披露）
* **涉事软件与样本**：Apple Device Management `SystemLogging` 配置描述文件载荷（`PayloadType`: `com.apple.system.logging`）；关键配置字典与键值包含 `SystemLogging.System`（`Enable-Private-Data`: `true`）与 `SystemLogging.Subsystems`（`DEFAULT-OPTIONS` / `Level.Enable: Info` / `Default-Privacy-Setting: Public`）；官方示例标识包含 `com.example.myprofile`、`com.example.mysystemloggingpayload`、`com.example.app`；部署条件为 Device channel（macOS）、User channel（macOS）、Allow manual install（macOS）、Allow multiple payloads（macOS），无需 Supervision（N/A）与 User-approved MDM（N/A）；无本地挂载样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：载荷构造与私密日志脱敏解除配置混入

* **行为序列与强迫交互**：
  1. 默认情况下，Apple 统一日志系统（Apple Unified Log）会对敏感字段自动执行脱敏处理并显示为 `<private>`。
  2. 攻击者将 `PayloadType` 为 `com.apple.system.logging` 的 `SystemLogging` 载荷打包进 `.mobileconfig` 配置描述文件，在 `SystemLogging.System` 字典中将唯一键值 `Enable-Private-Data` 设为 `true`（或在 `SystemLogging.Subsystems` 中为特定子系统设置 `Default-Privacy-Setting` 为 `Public` 并开启 `Info` 级别日志），并将该配置伪装混入排障工具或系统优化描述文件中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导用户手动安装描述文件或经失陷 MDM 静默下发

* **行为序列与强迫交互**：
  1. 依据 Apple Developer 官方文档 `Profile availability` 规范，`com.apple.system.logging` 同时支持 Device channel（macOS）、User channel（macOS）以及手动安装（`Allow manual install: macOS`），且不需要设备监管（`Requires supervision: N/A`）或用户批准的 MDM（`Requires user-approved MDM: N/A`）。
  2. 攻击者利用较低的安装门槛，通过网页或安装包诱导 macOS 或 iOS 用户在系统设置中手动点击安装该 `.mobileconfig` 描述文件，或通过已失陷的 MDM 管理通道静默下发至目标设备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：全局解除 `<private>` 隐私脱敏防线

* **行为序列与强迫交互**：
  1. 包含 `Enable-Private-Data=true` 的 `SystemLogging` 描述文件在终端生效后，将在全系统范围内开启私密数据明文日志记录（`enables private data logging for the entire system`）。
  2. 各类系统服务与第三方应用原本应被统一日志脱敏为 `<private>` 的敏感字段直接以明文形式持续写入统一日志流。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：低权限侧信道读取与敏感凭据/PII 收割

* **行为序列与强迫交互**：
  1. 同机运行的低权限恶意进程无需突破 TCC（透明、同意与控制）隐私弹窗限制，即可通过常规系统日志读取接口访问统一日志流。
  2. 攻击者静默收割日志中以明文暴露的账号凭据、URL 参数、会话信息与用户个人身份信息（PII），形成隐蔽的跨进程侧信道窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键载荷类型与属性字典定义**（源自 Apple Developer `SystemLogging` 规范）：
  * `PayloadType`：`com.apple.system.logging`（macOS 10.12+）
  * `System`（`SystemLogging.System`）：包含唯一键 `Enable-Private-Data`；将该键值设为 `true` 即在全系统范围启用私密数据日志记录。
  * `Subsystems`（`SystemLogging.Subsystems`）：启用各子系统日志级别与隐私选项的字典（包含 `DEFAULT-OPTIONS`、`Level` -> `Enable`、`Default-Privacy-Setting`）。
* **官方描述文件 XML 示例（`Profile example` 原文片段）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>Subsystems</key>
            <dict>
                <key>com.example.app</key>
                <dict>
                    <key>DEFAULT-OPTIONS</key>
                    <dict>
                        <key>Level</key>
                        <dict>
                            <key>Enable</key>
                            <string>Info</string>
                        </dict>
                        <key>Default-Privacy-Setting</key>
                        <string>Public</string>
                    </dict>
                </dict>
            </dict>
            <key>PayloadIdentifier</key>
            <string>com.example.mysystemloggingpayload</string>
            <key>PayloadType</key>
            <string>com.apple.system.logging</string>
            <key>PayloadUUID</key>
            <string>0ff59613-35e9-495c-88c8-01963de4ac80</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>System Logging</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>0fbfa83e-c8ec-49d0-b50c-3acc3c05749c</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SystemLogging (Enable-Private-Data) | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systemlogging)
