# [sample] Anatsa_VLCMediaPlayer_d65ae353（冒充开源播放器 VLC MediaPlayer 与伪造 Android 签名无障碍木马样本）

* **攻击类型**：Android 高危权限诱导 · 开源软件品牌冒名、无障碍服务滥用与动态 DEX 加载木马（Anatsa / TeaBot 家族）
* **活跃时间与地区**：2025–2026 年在野捕获（来源 MalwareBazaar）；具体地域、感染量与涉案金额原文未单独披露（关联主事件波及 831 家金融机构）
* **涉事软件与样本**：
  * **伪装应用与包名**：`VLC MediaPlayer`（包名 `donor.mutual.draft`，冒充官方包名 `org.videolan.vlc`）
  * **恶意家族**：`Anatsa / TeaBot`
  * **SDK 与体量**：`minSdk=24 -> targetSdk=30`，未加壳单 DEX（`831,488` 字节）
  * **签名证书**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Moun`（通用伪造 Android 证书）
  * **权限与敏感 API**：原静态表记核心 `23` 项权限，本地清单全量实测声明 `27` 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`；DEX 命中 `dynamic_dex_loader`；内嵌 HTML/JS 资产 `15` 份
  * **完整 SHA-256**：`d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_d65ae353ce5d_d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_d65ae353ce5d975c.apk`

---

### 攻击链路完整还原

#### 阶段 1：知名开源播放器品牌冒名投放

* **行为序列与强迫交互**：
  1. 攻击者冒用知名开源播放器 `VLC MediaPlayer` 的应用名称，但打包时使用无关包名 `donor.mutual.draft`（非官方包名 `org.videolan.vlc`）与通用伪造 `CN=Android` 测试证书，诱使寻找影音播放软件的用户下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：影音播放功能强绑与无障碍权限诱导

* **行为序列与强迫交互**：
  1. 作为影音播放器本无需全局无障碍权限，但该样本在 `AndroidManifest.xml` 中注册无障碍服务（`BIND_ACCESSIBILITY_SERVICE`），并在启动后以解锁播放或组件功能为借口诱导用户进入系统无障碍设置列表开启服务。
  2. 在同系列“影音功能强绑无障碍”真机 UTG 参照序列中，恶意应用先弹出 `"Attention"` 提示框声称必须启用对应无障碍服务才能继续观看视频，引导进入系统无障碍列表及完全控制授权确认弹窗；若用户点击拒绝（`Deny`）并返回，应用在数秒内反复重弹同一诱导弹窗，剥离正常跳过入口以持续施压迫使授权。
* **真实诱骗原话 / 界面文案**：

> **【同序列真机参照弹窗文案（影音功能强绑无障碍通用流转参照）】**
> * `"Attention: To continue watching the video on your phone, you must enable Streaming Video Optimization (SVO), select it in the menu and turn it on!"`（注意：要在手机上继续观看视频，你必须启用流媒体视频优化（SVO），在菜单中选择并将其打开！）

![阶段 2 实景（同机制真实参照）：以继续观看视频为借口弹出诱导框、跳转系统无障碍列表定位服务并触发完全控制授权确认弹窗，及拒权后循环重弹阻断的 9 步真机 UTG 参照](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 3：动态 DEX 加载与远控窃密

* **行为序列与强迫交互**：
  1. 样本采取“静态壳薄、动态载荷重”的布局，在取得无障碍、悬浮窗（`SYSTEM_ALERT_WINDOW`）及短信读写权限后，通过 `dynamic_dex_loader` 加载真实远控与银行钓鱼载荷。
  2. 依托包内 `15` 份 HTML/JS 资产以及 `QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 权限，实施已安装应用侦测、界面覆盖钓鱼与短信拦截窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与清单实测**：APK 未加壳，包含单一 `classes.dex`（`831,488` 字节），`minSdk=24 -> targetSdk=30`。`AndroidManifest.xml` 声明 `27` 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。
* **静态与动态解耦对抗**：DEX 仅薄壳式保留 `dynamic_dex_loader` 等加载逻辑，而将 `15` 份 HTML/JS 覆盖模板预置于资源中，真实远控逻辑延迟动态加载。
* **身份与证书冲突**：应用显示名称为 `VLC MediaPlayer`，与包名 `donor.mutual.draft` 及伪造证书 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Moun` 均存在明显冲突。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （本篇为 MalwareBazaar 在野捕获单包实样档案，无新增外部网页报告链接；关联父级事件：`[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md`）
* **真实下载样本**：
  * **SHA-256**：`d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91`
  * **本地归档路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_d65ae353ce5d_d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.zip`（密码 `infected`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_d65ae353ce5d975c.apk`
