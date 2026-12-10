# [事件] Android悬浮窗权限SYSTEM_ALERT_WINDOW诱导与仿冒登录叠加（NowSecure）

* **攻击类型**：Android 屏幕覆盖层恶意软件（Overlay Malware）与点击劫持提权（`SYSTEM_ALERT_WINDOW` + `BIND_ACCESSIBILITY_SERVICE` / "Cloak and Dagger"）
* **活跃时间与地区**：2017 年 5 月 25 日披露（结合 2017 年 5 月 UCSB 与佐治亚理工学院发布的 "Cloak and Dagger" 研究及 ESET 披露事件） · 全球（Google Play 官方商店及第三方应用市场） · 据 Cloak and Dagger 论文统计，Google Play 上约有 **10%** 的应用使用了 `SYSTEM_ALERT_WINDOW` 权限
* **涉事软件与样本**：伪装为无害工具的恶意软件（如 ESET 披露的 Google Play 恶意手电筒应用，实为银行木马）；演示恶意样本：`android-overlay-malware-example`（GitHub：`https://github.com/geeksonsecurity/android-overlay-malware-example`，针对 Skype 登录页演示）；涉权权限：`SYSTEM_ALERT_WINDOW`（"Draw On Top" / "Draw Over App"，显示在其他应用上层）、`BIND_ACCESSIBILITY_SERVICE`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无害应用伪装分发与悬浮窗心智铺垫
* **行为序列与强迫交互**：
  1. 攻击者将恶意代码伪装成日常无害实用工具（典型案例包括 ESET 发现的伪装手电筒的银行木马）上传至 Google Play 官方商店或第三方应用市场，绕过初期应用审核。
  2. 用户平时对 Facebook Messenger 聊天泡泡（"chat head"）或 LastPass 等正规应用的屏幕覆盖层（Draw On Top）习以为常，且未曾察觉自身何时授予了该权限，从而大幅降低了对同类悬浮窗行为的警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借系统版本机制静默获取或诱导授予 `SYSTEM_ALERT_WINDOW` 权限
* **行为序列与强迫交互**：
  1. 虽然 Android 6.0（Marshmallow，API Level 23）引入了运行时权限弹窗机制，但 `SYSTEM_ALERT_WINDOW` 存在特殊豁免路径：
     - 若恶意应用将目标版本设为较低 API 级别（如 Android 5 Lollipop 的 API Level 22），Google Play 商店会在安装时直接授予 `SYSTEM_ALERT_WINDOW`，无任何运行时权限提示。
     - 若设备运行 Android 6.0.1 及以上系统，从 Google Play 安装请求 `SYSTEM_ALERT_WINDOW` 的应用时，该权限会被**默认自动授予**。
  2. 仅当设备运行 Android 6.0.0 且应用面向 API Level 23 及以上构建，或用户从第三方应用商店侧载安装 APK 时，系统才会要求用户在“设置 -> 应用 -> 特殊权限 -> 显示在其他应用上层（Draw over other apps）”中手动开启该权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：目标应用启动触发全屏高仿覆盖层或“镂空”点击劫持
* **行为序列与强迫交互**：
  1. **仿冒登录页叠加（Overlay Phishing，以 `android-overlay-malware-example` 演示 Skype 攻击为例）**：恶意应用驻留后台等待特定目标应用启动；当用户打开 **Skype**（或目标银行应用）时，恶意应用立即通过 `SYSTEM_ALERT_WINDOW` 在真实登录页面正上方弹出像素级仿冒的虚假登录界面。此时 Android 系统没有任何机制能够向宿主目标应用提示其界面正被其他应用遮挡覆盖。
  2. **勒索/恐吓覆盖层变体（Overlay Extortion）**：报告指出恶意软件还可弹出持续遮挡屏幕的覆盖层，向受害者索要信用卡信息才肯关闭窗口（使部分用户误以为文件已被加密或无法访问，实际上用户文件并未被加密）。
  3. **“Cloak and Dagger” 双权限点击劫持（Clickjacking）**：加州大学圣巴巴拉分校（UCSB）与佐治亚理工学院研究人员演示，攻击者可结合 `SYSTEM_ALERT_WINDOW` 与 `BIND_ACCESSIBILITY_SERVICE`，在屏幕上绘制带有“镂空点击孔（holes）”的覆盖层，诱骗用户点击看似正常的覆盖界面，实则穿透点击（clicking through）其背后的系统设置界面，经多次重复诱导后即可在用户毫不知情的情况下授予足够权限并完全接管 Android 设备。
* **真实诱骗原话 / 界面文案**：
> **【原文转述话术（覆盖层索密与勒索诱导特征）】**
> * 虚假覆盖层在目标应用顶部向用户索取账号登录凭据，或弹出欺诈性界面索要信用卡信息以换取覆盖层消失（利用用户希望关闭遮挡窗口的心理迫使其交出敏感信息）。

#### 阶段 4：窃取凭据回传与撤除覆盖层掩盖痕迹
* **行为序列与强迫交互**：
  1. 受害者在叠加于真实页面之上的虚假登录表单中输入账号密码（或信用卡信息）以试图关闭当前提示或完成登录。
  2. 恶意应用截取用户输入并发送至攻击者控制的远程服务器（attacker's server）。
  3. 凭据回传完成后，恶意覆盖层立即撤除消失，将底层真实的 Skype 登录页面重新暴露给用户，从而掩盖中间人界面劫持的异常痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NowSecure (2017-05-25) — Android Overlay Malware and the System Alert Window Permission Explained](https://www.nowsecure.com/blog/2017/05/25/android-overlay-malware-system-alert-window-permission)
