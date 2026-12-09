# [sample] AhMyth（ahmyth.mine.king.ahmyth / bfc577ea）降级 targetSdk=18 绕过运行时授权弹窗窃听木马样本剖析

* **攻击类型**：高危权限诱导 · `targetSdk=18` 降级绕过运行时权限模型（安装期/复核页一次性全量授信通信窃听木马）
* **活跃时间与地区**：2026-03-16 首发在野样本（本机分析日期 2026-12-06）· 具体投放地区与感染量未在单包档案中披露
* **涉事软件与样本**：家族 `AhMyth RAT`；包名 `ahmyth.mine.king.ahmyth`（界面显示名 `AhMyth`）；`minSdk=10`、`targetSdk=18`（Android 4.3）；签名 `AOSP 测试签名`；文件大小 `269,784` 字节；无无障碍服务，直接申报 15 项权限（含 `CAMERA`、`RECORD_AUDIO`、`READ_CALL_LOG`、`READ_CONTACTS`、`READ_SMS`、`SEND_SMS`、`MODIFY_AUDIO_SETTINGS`）；SHA-256 `bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_bfc577ea1b9b_bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_bfc577ea1b9b3266.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简体积构建与低版本 SDK 侧载投递

* **行为序列与强迫交互**：
  1. 攻击者使用开源 `AhMyth` 框架编译生成仅 `269,784` 字节的极简 APK 安装包，保留默认包名 `ahmyth.mine.king.ahmyth` 与 AOSP 测试密钥签名。
  2. 该样本故意将 `targetSdkVersion` 压低至 `18`（对应 Android 4.3，早于 Android 6.0 引入的运行时动态授权模型），借助绕过商店校验的侧载方式向目标设备投递。
* **真实诱骗原话 / 界面文案**：原文未披露投递页面与传播话术。

#### 阶段 2：借系统安装期确认或 ReviewPermissionsActivity 打包放行全量权限

* **行为序列与强迫交互**：
  1. 在旧版 Android 系统侧载安装时，因 `targetSdk=18` 适用旧版安装期授权机制，用户在点击「安装」确认的瞬间即自动授予清单内全部 15 项权限，无需触发任何运行时逐项弹窗。
  2. 在较新 Android 系统上运行时，系统拉起权限复核页面（`ReviewPermissionsActivity`），将 `Camera`、`Files and media`、`SMS`、`Phone`、`Call logs`、`Microphone`、`Location` 与 `Contacts` 全部设为默认开启状态，引导用户一键点击 `Continue` 全部放行。
* **真实诱骗原话 / 界面文案**：

> **【系统权限复核界面实录（真机实采）】**
> * `"Choose what to allow AhMyth to access"`（选择允许 AhMyth 访问的内容）
> * 开关条目清单：`Camera (take pictures and record video)`、`Files and media (access photos, media, and files on your device)`、`SMS (send and view SMS messages)`、`Phone (make and manage phone calls)`、`Call logs (read and write phone call log)`、`Microphone (record audio)`、`Location (access this device's location)`、`Contacts (access your contacts)`

![阶段 2 实景（本机实拍）：系统浅色权限复核页顶部显示 AhMyth，默认全选相机、文件媒体、短信、电话、通话记录、麦克风、位置与通讯录 8 项高敏权限并等待用户点击 Continue 放行](../../../../assets/samples/android/bfc577ea1b9b_emu_step1.png)

#### 阶段 3：免无障碍交互直接开启全量通信窃听

* **行为序列与强迫交互**：
  1. 样本无需引导用户进入系统无障碍设置页或额外开启辅助功能，打包授权完成后即可直接调用麦克风录音、摄像头拍照、读取通话记录与通讯录，并收发/拦截短信验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与落盘校验**：
  * 本地落盘 APK 体积精确为 `269,784` 字节，文件头魔数为 `50 4b 03 04`（标准 PK/ZIP 封装的 APK 容器），未自述商用加壳。
* **SDK 降级与签名特征**：
  * 配置 `minSdk=10`、`targetSdk=18`，利用 Android 向后兼容机制规避 Android 6.0+ 动态权限逐项拦截。
  * 使用 AOSP 测试签名，包名为未加混淆的 `ahmyth.mine.king.ahmyth`。
* **权限清单特征**：
  * 共申报 15 项权限，不依赖无障碍服务，直接集中声明 `CAMERA`、`RECORD_AUDIO`、`READ_CALL_LOG`、`READ_CONTACTS`、`READ_SMS`、`SEND_SMS`、`MODIFY_AUDIO_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库单包逆向归档）
* **真实下载样本**：
  * `AhMyth` 加密归档（密码 `infected`，SHA-256：`bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9`）：[AhMyth_bfc577ea1b9b_bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_bfc577ea1b9b_bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.zip) / [bfc577ea1b9b...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bfc577ea1b9b3266/bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.zip)
  * `AhMyth` 解包 APK：[AhMyth_bfc577ea1b9b3266.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_bfc577ea1b9b3266.apk) / [bfc577ea1b9b...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bfc577ea1b9b3266/bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.apk)
