# [事件] Apple官方Dock（com.apple.dock 与 Dock.StaticItem）描述文件规范揭示恶意.mobileconfig在程序坞钉死不可移除钓鱼入口风险

* **攻击类型**：高危权限诱导 · 恶意 `.mobileconfig` 配置描述文件锁定 macOS 程序坞（Dock）不可移除常驻钓鱼/恶意入口
* **活跃时间与地区**：2026-06 归档（规范支持 macOS 10.7+，其中 `show-recents`、`dblclickbehavior-immutable` 等字段支持 macOS 10.14+，`showrecents-immutable`、`windowtabbing` 等字段支持 macOS 10.15+） · 全球 · 无具体发案量、感染量或涉案金额披露（属官方描述文件配置滥用风险解析）
* **涉事软件与样本**：Apple 官方配置描述文件载荷 `Dock`（`PayloadType`: `com.apple.dock`）及子对象 `Dock.StaticItem`；高风险控制字段：`static-apps`（`[Dock.StaticItem]`，程序坞应用区不可移除条目）、`static-others`（`[Dock.StaticItem]`，程序坞文档区不可移除条目）、`static-only`（`boolean`，仅启用静态数组并忽略可移除的 `persistent-apps` 与 `persistent-others`）、`contents-immutable`（`boolean`，禁止修改 Dock 内容）、`showrecents-immutable`（`boolean`，禁用「显示最近使用的应用程序」复选框，macOS 10.15+）、`position-immutable` / `size-immutable` / `autohide-immutable` 等外观锁定字段；可用性约束：`Device channel: macOS`、`User channel: macOS`、`Allow manual install: macOS`，`Requires supervision` / `Requires user-approved MDM` / `Allowed in user enrollment` / `Allow multiple payloads` 均为 `N/A`；无具体恶意样本包名、开发者、C2 或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：封装包含 `Dock.StaticItem` 静态锁定项的恶意描述文件

* **行为序列与强迫交互**：
  1. Apple 官方 `Dock` 载荷（`PayloadType: com.apple.dock`）允许通过 `.mobileconfig` 集中配置 macOS 10.7+ 的程序坞行为与图标条目。
  2. 攻击者可将高仿网银、企业门户的 WebClip 快捷方式或虚假安装器/工具入口封装进 `static-apps`（应用侧）或 `static-others`（文档侧）的 `Dock.StaticItem` 数组中。
  3. 同时攻击者可将 `contents-immutable` 设为 `true` 以禁用程序坞更改，将 `static-only` 设为 `true` 强制忽略用户可自行移除的 `persistent-apps` / `persistent-others` 条目，并可配合 `showrecents-immutable`、`position-immutable`、`size-immutable` 等布尔键锁定界面外观。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导用户手动安装 `.mobileconfig` 或经恶意 MDM 下发

* **行为序列与强迫交互**：
  1. 根据 Apple 官方《Profile availability》规范，`com.apple.dock` 支持直接在 macOS 上手动安装（`Allow manual install: macOS`），无需设备监管（`Requires supervision: N/A`）或用户批准的 MDM（`Requires user-approved MDM: N/A`）。
  2. 攻击者可通过网页下载、假冒配置指南等途径诱导用户手动打开并安装 `.mobileconfig` 描述文件，或经已控制的恶意 MDM 通道批量下发至终端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：恶意入口钉死在程序坞且常规方式无法移除

* **行为序列与强迫交互**：
  1. 描述文件安装生效后，写入 `static-apps` 或 `static-others` 的 `Dock.StaticItem` 条目立即固定于受害者 macOS 程序坞的应用区或文档区。
  2. 依据 Apple 官方定义，这两类静态数组中的条目「无法被用户从该位置移除」（`"users can’t remove from that location"`）；叠加 `contents-immutable: true` 后，普通用户无法通过将其拖出程序坞或右键菜单移除的常规方式清理该图标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：高频视觉入口误触风险与端侧静态审计边界

* **行为序列与强迫交互**：
  1. 程序坞作为 macOS 桌面最显眼的高频交互入口，被钉死的仿冒图标极易在用户日常办公中诱发反复误点击，从而持续触发钓鱼登录页或二次载荷激活。
  2. 端侧安全检测引擎在对外部 `.mobileconfig` 进行静态检查时，应重点核查是否夹带 `com.apple.dock` 载荷及 `static-apps`、`static-others`、`static-only`、`contents-immutable` 等字段，阻断非企业合法 MDM 向个人 Mac 程序坞锁定未知可执行或网页快捷入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Apple 官方文档给出的 `Dock`（`PayloadType: com.apple.dock`）配置描述文件示例，展示了程序坞大小、位置、动画及各类 `*-immutable` 锁定键的 PLIST 定义方式（实际恶意配置可在此结构内进一步注入 `static-apps` / `static-others` [`Dock.StaticItem`] 与 `contents-immutable`）：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>tilesize</key>
            <integer>40</integer>
            <key>size-immutable</key>
            <true/>
            <key>magnification</key>
            <true/>
            <key>magnify-immutable</key>
            <true/>
            <key>largesize</key>
            <integer>100</integer>
            <key>magsize-immutable</key>
            <true/>
            <key>orientation</key>
            <string>left</string>
            <key>position-immutable</key>
            <true/>
            <key>mineffect</key>
            <string>genie</string>
            <key>mineffect-immutable</key>
            <true/>
            <key>windowtabbing</key>
            <string>manual</string>
            <key>windowtabbing-immutable</key>
            <true/>
            <key>dblclickbehavior</key>
            <string>maximize</string>
            <key>dblclickbehavior-immutable</key>
            <true/>
            <key>minimize-to-application</key>
            <true/>
            <key>minintoapp-immutable</key>
            <true/>
            <key>launchanim</key>
            <true/>
            <key>launchanim-immutable</key>
            <true/>
            <key>autohide</key>
            <false/>
            <key>autohide-immutable</key>
            <true/>
            <key>show-process-indicators</key>
            <false/>
            <key>showindicators-immutable</key>
            <true/>
            <key>show-recents</key>
            <false/>
            <key>showrecents-immutable</key>
            <true/>
            <key>PayloadIdentifier</key>
            <string>com.example.mydockpayload</string>
            <key>PayloadType</key>
            <string>com.apple.dock</string>
            <key>PayloadUUID</key>
            <string>8d443602-52f2-48ff-aaa9-35b16c7c54c9</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Dock</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>c139d3e0-5468-43b0-90bf-5e05b2e8cd6f</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dock (com.apple.dock / Dock.StaticItem) | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/dock)
