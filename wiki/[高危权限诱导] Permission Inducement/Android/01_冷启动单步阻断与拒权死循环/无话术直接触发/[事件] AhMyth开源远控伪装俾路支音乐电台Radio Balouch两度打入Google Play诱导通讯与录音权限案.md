# [事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案

* **攻击类型**：高危权限诱导 / 官方商店伪装间谍远控木马（Trojanized Streaming App / Open-Source AhMyth RAT）
* **活跃时间与地区**：2019 年 3 月 30 日注册 C2 域名，2019 年 7 月 2 日与 7 月 13 日先后两次上架 Google Play 商店（分别在举报后 24 小时内及短时间内下架），2019 年 8 月 22 日由 ESET 公开披露；主要针对南亚与中东俾路支语地区（Balochistan）音乐听众；Google Play 两个版本均累计获得 `100+` 次安装（分别显示 13 条与 17 条 5.0 星评价），YouTube 宣传视频播放 25 次。关联本地在野 AhMyth 实样涵盖 2024 年仿冒手电筒拼写欺诈变体及 2025 年 9 月–2026 年 3 月极简 15 权限原版远控实样
* **涉事软件与样本**：
  * **Google Play 伪装应用**：`Radio Balouch`（又名 `RB Music`），开发者名 `Balouch Software Group`，分类 `Music & Audio`（PEGI 3 / Contains ads），ESET 检出名 `Android/Spy.Agent.AOX`；宣传网站兼 C&C 服务器域名 `radiobalouch[.]com`（HTTP/1.1 明文回传）；样本 SHA-1：`F2000B5E26E878318E2A3E5DB2CE834B2F191D56`、`AA5C1B67625EABF4BD839563BF235206FAE453EF`
  * **关联本地实样 1（Google Play 拼写仿冒手电筒 + 无障碍定向监控社交应用）**：应用名 `Flashlight`、包名 `com.android.vendng`（少字母 `i` 仿冒 `com.android.vending`），声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`），SHA-256 `1e1e23c920eeaca8e9ffc1f946fcb978fa2419815b7b5dcf9a1cca9b934f8c4b`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_1e1e23c920eeaca8.apk`）
  * **关联本地实样 2（`targetSdk=18` 降级打包授权实样）**：包名 `ahmyth.mine.king.ahmyth`（15 项隐私权限、无无障碍），SHA-256 `bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_bfc577ea1b9b_bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_bfc577ea1b9b3266.apk`）
  * **关联本地实样 3（2025-09 裸 IP C2 远控实样 `hhh.apk`）**：包名 `ahmyth.mine.king.ahmyth`、15 项隐私权限（无无障碍）、硬编码 C2 `http://182[.]92[.]96[.]11:42474?model=`、签名文件 `META-INF/SSS.RSA`，SHA-256 `cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_cdd0d2e6639b_cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_cdd0d2e6639bfb11.apk`）
  * **关联本地实样 4（2025-09 同源裸 IP C2 远控实样 `Ahmyth.s.apk`）**：包名 `ahmyth.mine.king.ahmyth`、15 项隐私权限（无无障碍）、共用硬编码 C2 `http://182[.]92[.]96[.]11:42474?model=`、签名文件 `META-INF/CERT.RSA`，SHA-256 `0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_0c485d9cbf8a_0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_0c485d9cbf8aae82.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店与社交渠道伪装真实电台应用引流安装

* **行为序列与强迫交互**：
  1. 攻击者于 2019 年 3 月 30 日注册域名 `radiobalouch[.]com`，并在自建网站、Instagram 账号（个人资料附带应用下载链接）及 YouTube 频道（发布 47 秒宣传视频）同步推广名为 `Radio Balouch`（`RB Music`）的俾路支民族音乐网络广播应用。
  2. 攻击者将开源远程管理工具 `AhMyth`（2017 年底公开）直接整合进具备完整在线电台流媒体播放功能的 `RB Music` 安装包中，在未经深度代码混淆与加壳的情况下先后两次通过 Google Play 商店安全审核（2019 年 7 月 2 日被举报后 24 小时内下架，7 月 13 日再次改版上架并再度被下架），从 Google Play 被移除后仍在第三方 Android 应用商店继续传播。
  3. 用户在 Google Play 搜索并看到 5.0 星好评、百余次下载量以及标注“播放正版在线俾路支音乐与娱乐广播”的商店详情页后放松警惕并点击 `Install` 安装。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店详情页介绍原话（`RB Music` / `Balouch Software Group`）】**
> * `"The best Balouch music and entertainment from Radio Balouch on your device!"`（在您的设备上收听来自 Radio Balouch 最棒的俾路支音乐与娱乐内容！）
> * `"Play online music — There are millions of free online songs for listening with just one touch"`（在线播放音乐——百万首免费在线歌曲一键畅听）

![阶段 1 实景（报告原图）：ESET 披露两次上架 Google Play 的恶意电台应用 RB Music（Balouch Software Group）商店详情页对比](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-a374164130_97a527c3.png)

#### 阶段 2：借正常流媒体收听与社交分享为由分段诱导高敏权限

* **行为序列与强迫交互**：
  1. **Radio Balouch（RB Music）应用内交互**：应用在 Android 4.2 及以上设备首次启动后，首先要求用户选择偏好语言（英语 `English` 或波斯语 `Farsi`）。随后分步索取敏感运行时权限：
     - **第一步索取设备文件与存储访问权限**：以“支持离线音乐播放（offline playback）”的合理用途为借口；若用户拒绝该权限，RB Music 将拒绝继续运行。
     - **第二步索取通讯录（Contacts）访问权限**：以“方便用户将应用轻松分享给好友”为借口诱导放行；即便用户拒绝此项权限，应用前台功能仍可正常运行。
  2. **关联本地 AhMyth 实样扩展变体**：
     - 在低版本兼容伪装变体（`bfc577ea1b9b` 与 `0c485d9cbf8a`）中，应用通过低 `targetSdk` 触发系统级权限汇总确认页（`"Choose what to allow AhMyth to access"`），将相机、文件与媒体、短信、电话、通话记录、麦克风、定位与通讯录 8 类权限一次性打包默认全开，诱导用户直接点击 `Continue`。
     - 在拼写仿冒手电筒变体（`1e1e23c920ee`）中，应用在手电筒 SOS 界面上方依次弹出电池后台豁免（`"Let app always run in background?"`）、相机、定位、录音、通讯录、电话管理权限，并在提供可取消弹窗的同时夹带跳转系统无障碍设置，且服务描述直接复用 `"Flashlight"` 掩盖其对社交聊天窗口的监听范围。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Radio Balouch 存储与通讯录权限诱导理由）】**
> * 应用以实现音乐“离线播放（offline Abspielen von Musik）”为由强制要求授予设备文件访问权限，否则无法继续使用；随后以“便于将应用分享给朋友（mit Freunden teilen）”为由诱导开放通讯录访问权限。
>
> **【本地实样系统权限汇总与后台豁免弹窗文案（`bfc577ea1b9b` / `0c485d9cbf8a` / `1e1e23c920ee` 实拍）】**
> * `"Choose what to allow AhMyth to access"`（选择允许 AhMyth 访问的内容）
> * `"Let app always run in background? Allowing Flashlight to always run in the background may reduce battery life."`（允许应用始终在后台运行？允许 Flashlight 始终在后台运行可能会缩短电池续航。）
> * `"Allow Flashlight to take pictures and record video?"` / `"Allow Flashlight to record audio?"` / `"Allow Flashlight to access your contacts?"`（允许 Flashlight 拍照和录像？/ 允许 Flashlight 录音？/ 允许 Flashlight 访问您的通讯录？）

![阶段 2 实景（本机实拍）：AhMyth 实样（bfc577ea1b9b）触发系统汇总授权页诱导一次性放行相机、短信、电话、录音与通讯录等全部权限](../../../../assets/samples/android/bfc577ea1b9b_emu_step1.png)

![阶段 2 实景（本机实拍）：AhMyth 同源实样（0c485d9cbf8a）触发系统汇总授权页“Choose what to allow AhMyth to access”](../../../../assets/samples/android/0c485d9cbf8a_emu_step1.png)

![阶段 2 实景（本机实拍）：AhMyth 拼写仿冒手电筒变体（1e1e23c920ee）冷启动连续索取后台保活、相机、定位、录音、通讯录与电话权限 8 帧实测流转](../../../../assets/samples/android/1e1e23c920ee_utg_storyboard.png)

#### 阶段 3：设置虚假注册/登录墙套取可复用密码

* **行为序列与强迫交互**：
  1. 完成权限向导并进入 Radio Balouch 主界面及设置页面后，应用向用户提供「注册（Register）」与「登录（Log in）」入口。
  2. 该注册机制并不执行真实账号校验——**用户输入任意内容均会直接进入“已登录（eingeloggt）”状态**，其实际目的是诱使习惯跨平台复用密码的用户提交常用邮箱或个人口令。
* **真实诱骗原话 / 界面文案**：原文未披露注册/登录页按钮之外的完整提示文案。

#### 阶段 4：以在线广播为掩护后台运行 AhMyth 窃密回传

* **行为序列与强迫交互**：
  1. Radio Balouch 在前台持续正常播放俾路支民族音乐网络广播流，使受害者误以为软件功能正常、安全无害。
  2. 与此同时，内嵌的 `AhMyth` 远控后门在后台静默运行，持续向与官网同源的 C&C 服务器 `radiobalouch[.]com`（通过未加密的 HTTP/1.1 协议）窃取并回传设备通讯录数据、本地存储文件，并支持受控终端静默对外发送短信（若应用同时取得默认短信角色，还可读取已存储短信），以及调用 AhMyth 家族通用的录音与通讯监控指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的前台话术（窃密过程在音乐播放后台静默执行）。

---

### 真实样本静态逆向与代码对抗特征

1. **Google Play 事件样本（`Android/Spy.Agent.AOX` / `Radio Balouch`）**：
   * 直接基于 GitHub 开源 `AhMyth` Android RAT 构建，未进行混淆、加壳或代码隐藏；网络通信全程采用明文 `HTTP/1.1` 直连域名 `radiobalouch[.]com`。
2. **本地关联 AhMyth 拼写仿冒变体（`1e1e23c920eeaca8e9ffc1f946fcb978fa2419815b7b5dcf9a1cca9b934f8c4b`）**：
   * **结构与伪装**：体积 `7,442,279` 字节，含 10 个未加壳 DEX（总计 `13,930,484` 字节）。包名 `com.android.vendng` 精准仿冒 Google Play 商店包名 `com.android.vending`（省略字母 `i`），应用名伪装为 `Flashlight`。
   * **Manifest 与无障碍配置对抗**：声明 35 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`。无障碍服务的 `android:description` 直接复用 `@string/app_name`（`"Flashlight"`）隐藏真实用途，却定向监听 `com.whatsapp`、Facebook 与 Twitter 等社交应用窗口。
3. **本地关联 AhMyth 极简 15 权限免无障碍实样群（`bfc577ea1b9b`、`cdd0d2e6639b`、`0c485d9cbf8a`）**：
   * **极简体积与零无障碍特征**：体积仅 `269,776`–`269,899` 字节（单 `classes.dex` 约 `507,224`–`508,912` 字节，无 `.so` 原生库），包名均保留开源默认 `ahmyth.mine.king.ahmyth`；三者均**不声明 `BIND_ACCESSIBILITY_SERVICE`**，仅通过 Manifest 15 项常规高危权限（`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`CAMERA`、`RECORD_AUDIO`、`ACCESS_FINE_LOCATION`、`READ_PHONE_STATE` 等）即可实现全量监听与窃密。
   * **共享基础设施与明文 C2**：`cdd0d2e6639b`（`hhh.apk`，证书 `META-INF/SSS.RSA`）与 `0c485d9cbf8a`（`Ahmyth.s.apk`，证书 `META-INF/CERT.RSA`）在 DEX 中共用同一硬编码明文 C2 地址 `http://182[.]92[.]96[.]11:42474?model=`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AhMyth-based Android Spyware Radio Balouch Twice Found on Google Play Store](https://www.welivesecurity.com/deutsch/2019/08/22/android-spyware-google-play-store)
* **真实下载样本**：
  * 本地落盘 AhMyth 仿冒手电筒实样（`com.android.vendng` / `Flashlight`）：SHA-256 `1e1e23c920eeaca8e9ffc1f946fcb978fa2419815b7b5dcf9a1cca9b934f8c4b` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_1e1e23c920eeaca8.apk`
  * 本地落盘 AhMyth `targetSdk=18` 实样：SHA-256 `bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9` · 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_bfc577ea1b9b_bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.zip` · 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_bfc577ea1b9b3266.apk`
  * MalwareBazaar 在野 AhMyth 实样（`hhh.apk`）：SHA-256 `cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd` · 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_cdd0d2e6639b_cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.zip` · 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_cdd0d2e6639bfb11.apk`
  * MalwareBazaar 在野 AhMyth 实样（`Ahmyth.s.apk`）：SHA-256 `0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed` · 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_0c485d9cbf8a_0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed.zip` · 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_0c485d9cbf8aae82.apk`
