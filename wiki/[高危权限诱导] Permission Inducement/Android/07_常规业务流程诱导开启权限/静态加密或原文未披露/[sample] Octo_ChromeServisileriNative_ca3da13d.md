# [sample] Octo_ChromeServisileriNative_ca3da13d（Android Octo 样本假冒 Google Chrome Native 壳解密与土耳其语错拼无障碍诱导案）

* **攻击类型**：Android 高危权限诱导 · 品牌冒充型恶意 Dropper、Native `.so` 二阶段 DEX 解密、高危电话/短信权限先行与土耳其语无障碍催权（`Octo` / `Coper` 家族）
* **活跃时间与地区**：2024 年在野活跃（2026-12-06 收录归档 · MalwareBazaar 样本池） · 土耳其语及多语言定向 Android 移动端目标
* **涉事软件与样本**：
  * **恶意家族**：`Octo`（`Coper / Octo` 家族，与 2025 年 Coper `fd1b4b38` 样本共享同源土耳其语错拼模板 `Servisileri`）
  * **伪装应用名称 / 包名**：桌面显示名 `Google Chrome` / 系统无障碍服务名 `Google Chrome` / 包名 `com.atlotzowj`（与 Google 官方包名完全无关）
  * **APK 文件与体积**：`Octo__ca3da13d69.apk`（521,311 字节，极简结构仅 17 个 ZIP 条目，含 1 个外层 DEX）
  * **核心解密组件**：四架构 Native 壳库 `libTCqnfQ.so`（运行期解密二阶段 DEX 载荷）
  * **SHA-256 哈希**：`ca3da13d69ce07ed9b31314f2404f9c6a2235067406b545d7b00517258cee9d6`
  * **关键高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE` / 通话管理相关运行时权限
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_ca3da13d69ce07ed.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简 Native 壳安装与运行时通话/短信权限先行索取

* **行为序列与强迫交互**：
  1. 样本以假冒 `Google Chrome` 浏览器形态落盘安装（包名 `com.atlotzowj`），APK 内仅含极简外层 DEX 与四架构 `libTCqnfQ.so` Native 壳。
  2. 真机 UTG 实测第 1–2 步显示，应用启动后先通过 `GrantPermissionsActivity` 连续弹出系统运行时权限授权框，以 `Google Chrome` 名义依次索要拨打与管理电话权限、发送与查看短信权限。
* **真实诱骗原话 / 界面文案**：

> **【系统运行时权限请求框文案（真机 UTG 实采原话）】**
> * `"Allow Google Chrome to make and manage phone calls?"`（允许 Google Chrome 拨打和管理电话吗？）
> * `"Allow Google Chrome to send and view SMS messages?"`（允许 Google Chrome 发送和查看短信吗？）
> * `"Allow"` / `"Deny"`（允许 / 拒绝）

#### 阶段 2：桌面退回驻留与土耳其语通知栏持续催权

* **行为序列与强迫交互**：
  1. 索取通话与短信权限后，真机第 3–4 步退回桌面启动器（`NexusLauncherActivity`），应用立即在顶部状态栏及下拉通知栏持续常驻黑色/深色通知卡片，以土耳其语催促用户启用 `"Google Chrome"` 服务。
  2. 在同家族跨窗催权行为序列中，部分变体还会在系统设置或无障碍列表页顶部并发压栈白色通知卡片与电池优化豁免对话框（见同序列参照图）。
* **真实诱骗原话 / 界面文案**：

> **【土耳其语常驻通知栏催权文案（真机 UTG 实采原话）】**
> * `"Servisi etkinleştirin"` / `"Google Chrome"`（请启用服务 / Google Chrome）
>
> **【同序列跨窗催权通知卡与后台运行请求参照文案】**
> * `"Update / Attention required"`（更新 / 需要注意）
> * `"Let app always run in background?"` / `"Allowing Install-app to always run in the background may reduce battery life."`（允许应用始终在后台运行吗？/ 允许 Install-app 始终在后台运行可能会缩短电池续航。）

![阶段 2 实景（同序列跨窗催权态参照原图）：系统无障碍列表页上方压栈显示通知引导卡片与后台运行授权对话框](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：空白标签 WebView 无障碍引导与土耳其语 Toast 强跳转

* **行为序列与强迫交互**：
  1. 真机第 5–8 步显示，点击通知后拉起空白标签 Activity（`com.atlotzowj.p013g`，`android:label` 置为空字符串以隐藏标题）承载的 WebView 引导页 `"Enable Accessibility Service"`，指示用户寻找 `'Google Chrome'` 并开启开关。
  2. 页面底部持续弹出土耳其语 Toast 提示 `"Lütfen Google Chrome ayarını etkinleştirin"`，同时在第 8 步顶部再次压栈显示 `"Servisi etkinleştirin / Google Chrome"` 通知横幅，形成多轮强迫跳转。
  3. 根据同源跨年度模板逆向指纹，其无障碍服务说明中包含土耳其语拼写错误 `"Servisileri"`（正确拼写应为 `Servisleri`），与 2025 年 Coper 样本 `fd1b4b38` 出自同一打包构建模板。
* **真实诱骗原话 / 界面文案**：

> **【应用内 WebView 无障碍引导页与土耳其语 Toast 文案（真机 UTG 实采原话）】**
> * `"Enable Accessibility Service"`（启用无障碍服务）
> * `"• Find 'Google Chrome'"`（• 找到 'Google Chrome'）
> * `"• Set switch ON"`（• 将开关设为开启）
> * `"Open Settings"`（打开设置）
> * `"Lütfen Google Chrome ayarını etkinleştirin"`（请启用 Google Chrome 设置）
>
> **【无障碍服务说明特征词（静态/同源模板指纹）】**
> * `"Servisileri"`（土耳其语「服务」的拼写错误形式，正确为 `Servisleri`）

![阶段 3 实景（真机实拍 8 帧 UTG 序列图）：记录以 Google Chrome 名义索要电话与短信权限、推送土耳其语通知 Servisi etkinleştirin 以及在 p013g WebView 页反复引导开启无障碍的完整路径](../../../../assets/samples/android/ca3da13d69ce_utg_storyboard.png)

#### 阶段 4：全窗口读屏控制与短信/设备管理接管

* **行为序列与强迫交互**：
  1. 诱导流程与二阶段控屏代码经 `libTCqnfQ.so` 运行期解密后，一旦受害者开启无障碍开关，木马即获得全窗口内容读取与界面操作能力，并利用已获批的短信权限拦截/发送短信。
  2. 借助 Manifest 声明的 `BIND_DEVICE_ADMIN` 权限锁定设备管理器状态，阻止用户在无障碍获权后常规卸载应用。
* **真实诱骗原话 / 界面文案**：后台窃密与控制阶段无新增前端文案披露。

---

### 真实样本静态逆向与代码对抗特征

* **Native 壳与极简 APK 封装（确定性字节核验）**：
  * APK 总计 521,311 字节，结构极其精简（仅 17 个 ZIP 条目），包含 1 个极简外层 DEX 与支持四架构的 Native 解密库 `libTCqnfQ.so`。
  * 真实无障碍诱导 HTML/引导文案与核心业务类均藏于 Native 运行期解密加载的二阶段 DEX 中，外层静态 DEX 元数据不直接暴露完整诱导文案。
* **AndroidManifest.xml 关键权限与组件配置**：
  * 清单明文声明：`BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。
* **混淆与主题对抗特征**：
  * 全部真实业务类名被混淆为单字母或双字符短名，如 `com.atlotzowj.p039n`、`p054s`、`p013g` 等。
  * `com.atlotzowj.p013g` 将 `android:label` 置为空字符串以隐藏标题栏信息；多数 Activity 使用 `Theme.AppCompat` 系列主题。
  * 无障碍服务说明中复现跨年度同源土耳其语拼写指纹 `Servisileri`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地实测在野样本逆向与真机 UTG 取证档案，无外部网页报告链接。
* **真实下载样本**：
  * SHA-256：`ca3da13d69ce07ed9b31314f2404f9c6a2235067406b545d7b00517258cee9d6`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_ca3da13d69ce07ed.apk`
