# [sample] UnknownFamily 伪装免费流媒体诱骗开启无障碍服务实测样本剖析（tzrat_stageB_b / feaa6fc6）

* **攻击类型**：高危权限诱导 · 假冒流媒体应用诱导开启 Android 无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）与悬浮窗权限（`SYSTEM_ALERT_WINDOW`）
* **活跃时间与地区**：首次捕获于 2026-12-03 06:15:57（MalwareBazaar 入库记录） · 样本界面含英文诱导文案及西班牙语底层水印字样，具体地域波及范围与感染量未披露
* **涉事软件与样本**：伪装品牌 `NETFLIX GRATIS` / `NovaFlix` · 原始样本文件名 `tzrat_stageB_b.apk`（体积 4,545,331 字节，标签 `signed`） · 关联父事件 `TZRat天泽远控与RatHat无障碍自配对无线调试ADB` · SHA-256 `feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/UnknownFamily_feaa6fc6fffe_feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/UnknownFamily_feaa6fc6fffee78c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒免费流媒体界面引导（播放优化前置诱饵）

* **行为序列与强迫交互**：
  1. 样本 `tzrat_stageB_b.apk` 启动后展示黑底红字的 `NETFLIX GRATIS` 仿冒流媒体页面，页面正中放置大尺寸红色圆形播放图标以模拟视频播放入口。
  2. 界面以“启用流畅播放（Enable Smooth Playback）”与“视频加速（video acceleration）”为由，通过 1、2、3 步编号卡片手把手指导用户前往系统设置开启无障碍服务，并在底部设置醒目的红色 `ENABLE NOW` 按钮触发跳转。
  3. 页面最下方以小号浅灰文字搭配黄色锁形图标声明“仅用于优化视频播放，不会收集或上传个人数据”，借隐私合规假象降低受害者戒备。
* **真实诱骗原话 / 界面文案**：

> **【应用内诱导页面标题与说明文案】**
> * `"NETFLIX GRATIS"`（免费版 Netflix）
> * `"Enable Smooth Playback"`（启用流畅播放）
> * `"One step to enjoy faster, smoother video"`（只需一步即可享受更快、更流畅的视频）
>
> **【三步分步操作引导卡片】**
> * `"1 Tap the button below — Go to system settings to enable video acceleration"`（1 点击下方按钮 —— 前往系统设置开启视频加速）
> * `"2 Find \"NovaFlix\" — Find and tap it in the downloaded services list"`（2 找到 `"NovaFlix"` —— 在已下载的服务列表中找到并点击它）
> * `"3 Turn on the switch — Enable it to enjoy smooth playback"`（3 打开开关 —— 开启即可享受流畅播放）
> * `"ENABLE NOW"`（立即启用）
>
> **【隐私免责掩护文案】**
> * `"This feature is only used to optimize video playback and will not collect or upload any personal data"`（此功能仅用于优化视频播放，不会收集或上传任何个人数据）

![阶段 1 实景（本机实拍）：NETFLIX GRATIS 黑底仿冒页面，居中红色播放键与 Enable Smooth Playback 三步引导卡片及 ENABLE NOW 按钮](../../../../assets/samples/android/feaa6fc6fffe_emu_step1.png)

#### 阶段 2：跳转系统无障碍设置并诱导授予完全控制权限

* **行为序列与强迫交互**：
  1. 用户点击 `ENABLE NOW` 后，应用引导跳转至 Android 系统 `Accessibility`（无障碍）设置列表。
  2. 受害者按照前期引导在已下载服务列表中找到伪装服务名称并进入详情页，点击启用开关后触发系统高危风险确认弹窗（`Allow ... to have full control of your device?`），列明“查看并控制屏幕（View and control screen）”与“查看并执行操作（View and perform actions）”。
  3. 一旦受害者点击 `Allow`，恶意组件即获得屏幕内容读取、界面自动化点击及跨应用覆盖控制能力。
* **真实诱骗原话 / 界面文案**：原文未披露本样本跳转系统页后的额外自绘弹窗话术。

![阶段 2 实景（本机实拍参照 · 同序列系统无障碍授权流转）：从 Android Accessibility 服务列表进入服务详情并弹出 Allow full control of your device 系统高危授权确认框](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：高危权限驻留与后续控屏对抗

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中结合声明 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 与 `QUERY_ALL_PACKAGES` 等 35 项权限，可在获取权限后枚举设备已安装应用并叠加全屏/半透明覆盖层。
  2. 原旧档案未进一步披露本样本在获权后的具体 C2 回连地址及受害资金收割明细。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体与多 DEX 结构**：未加壳标准 APK（体积 `4,545,331` 字节），包含 **16 个未加壳 DEX 文件**（总计 `19,772,447` 字节），未检出商用加壳特征；含原生库或内置逻辑隐藏外联地址，静态明文 URL 提取为空。
* **清单权限与敏感组件命中**：
  * `AndroidManifest.xml` 共声明 **35 项权限**。
  * 静态字节命中关键系统能力：`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。
* **诱导资源特征**：动态运行画面可见界面中同时存在英文字样引导卡片及底层隐约可见的西班牙语背景水印文本（`"recién agregad..."`），且第二步引导文本中带有未转义的反斜杠引号 `Find \"NovaFlix\"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2）](https://bazaar.abuse.ch/sample/feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2)
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2/`
  * SHA-256：`feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/UnknownFamily_feaa6fc6fffe_feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/UnknownFamily_feaa6fc6fffee78c.apk`
