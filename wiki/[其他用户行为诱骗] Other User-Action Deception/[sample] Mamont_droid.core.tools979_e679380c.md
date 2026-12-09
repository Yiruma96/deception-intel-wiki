# [sample] Mamont_droid.core.tools979_e679380c（Mamont 2025-09 Android 15 零无障碍样本：伪装照片诱饵结合俄语 OEM 手动授权话术与通知监听窃密）

* **攻击类型**：Android 金融银行木马（`Mamont`） · 即时通讯照片文件名诱饵侧载 + 零无障碍组合通知监听与短信/来电拦截 + 动态拼接设备品牌的俄语 OEM 手动授权引导
* **活跃时间与地区**：2025-09-20 首次捕获 · 面向俄语区用户及俄罗斯银行（Sber、T-Bank 等）客户 · 原归档记录未披露具体受害人数、发案量与涉案金额
* **涉事软件与样本**：
  * **伪装应用与桌面名**：`Photo(11)`（包名 `droid.core.tools979`，`minSdk=24` / `targetSdk=35`，适配 Android 15，体积 `3,693,338` 字节）
  * **签名证书**：随机机器生成自签名证书（`CN=GqM8DPh6, OU=CMqbTFIH, O=9kdu551n, L=Mw7XGHPt, ST=B8WhYfob, C=5b`）
  * **恶意家族**：`Mamont`
  * **核心组件与高危权限（33 项）**：零无障碍服务；注册通知监听服务 `droid.core.tools979.PushNotificationListenerService`，包含 `BROADCAST_SMS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`CALL_PHONE`、`SYSTEM_ALERT_WINDOW`、来电拦截（`Screening an incoming call`）、屏幕零亮度控制（`screen_brightness_zero`）与动态 DEX 加载（`dynamic_dex_loader`）
  * **SHA-256**：`e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Mamont_e679380c73b2_e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Mamont_e679380c73b2cfb3.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：即时通讯「照片文件」诱饵投递与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者在即时通讯软件中将恶意安装包命名为 `Photo(11)`，模仿“向你发送一张照片”的日常文件命名方式，诱导受害者下载并误装 APK。
  2. 样本包名为 `droid.core.tools979`，目标级别设置为 `targetSdk=35`（Android 15），并使用随机生成的自签名证书完成打包。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面伪装名】**
> * `"Photo(11)"`（伪装为即时通讯照片附件名诱导误装）

#### 阶段 2：面向 Android 15 各大 OEM 机型的俄语手动授权引导

* **行为序列与强迫交互**：
  1. 面对 Android 15 对无障碍权限的严格风控，该样本完全弃用 `AccessibilityService`，转而在启动后弹出俄语引导文案，并在文本占位符 `%s` 中动态填入 `Build.MANUFACTURER` / `Build.MODEL`（设备品牌及型号），声称系当前设备特性要求，诱导受害者手动前往系统设置开启全部权限。
  2. 随后分步引导受害者打开「通知访问权限」（一边标注用于读取其他应用 PUSH，一边又以「用于发送 PUSH」的虚假借口催促放行），并诱导开启 Android 14/15 `SCHEDULE_EXACT_ALARM` 精确闹钟权限以维持后台保活，催促完成所有授权后返回应用。
* **真实诱骗原话 / 界面文案**：

> **【应用内 OEM 手动权限引导弹窗文案（资源键采用随机混淆名 `str_mb6ky4` 等）】**
> * 分机型手动授权提示（`str_mb6ky4`）：`"Пожалуйста, включите все разрешения вручную (особенность устройства %s)"`（“请手动开启所有权限（设备 %s 的特性要求）”）
> * 诱导开启通知读取（`str_sypa5x`）：`"Включите доступ к уведомлениям для чтения PUSH от других приложений"`（“开启通知访问权限以读取其他应用的 PUSH”）
> * 虚假借口诱导通知权限（`str_tqs6ti`）：`"Пожалуйста, включите доступ к уведомлениям для отправки PUSH"`（“请开启通知访问权限以发送 PUSH”）
> * 催促授权并返回（`str_jujeiy`）：`"Пожалуйста, включите все разрешения и вернитесь в приложение"`（“请开启全部权限后返回应用”）
> * 诱导放行精确闹钟保活（`str_j13boe`）：`"Пожалуйста, разрешите использование точных будильников"`（“请允许使用精确闹钟”）

#### 阶段 3：静默拦截 PUSH 与短信验证码、屏蔽风控回拨并盗刷

* **行为序列与强迫交互**：
  1. 权限就绪后，后台运行 `droid.core.tools979.PushNotificationListenerService` 实时读取银行客户端发来的 PUSH 推送通知与一次性验证码。
  2. 叠加完整短信收发权限（`BROADCAST_SMS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`）静默执行俄语银行（如 Sber、T-Bank 等）的短信快捷转账指令。
  3. 同时利用来电拦截能力（`Screening an incoming call`）屏蔽银行反欺诈风控回拨电话，并配合屏幕零亮度调节（`screen_brightness_zero`）掩盖前台动作完成资金盗转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加密清单反解析与容器结构**：
  * 本地实样体积为 `3,693,338` 字节，仅含单个 `classes.dex`，无 `.so` 原生库与 HTML 资产。
  * 其 `AndroidManifest.xml` 进行了加密保护（自动化静态工具提取时报错 `password required`），用于对抗常规清单静态扫描与组件分析。
* **字符串资源键混淆与运行时品牌拼接**：
  * 核心引导文案资源键全部随机混淆（如 `str_mb6ky4`、`str_sypa5x`、`str_tqs6ti`、`str_jujeiy`、`str_j13boe`），并通过 `%s` 格式化占位符在运行期注入受害者手机厂商/型号以提升系统提示可信度。
* **零无障碍权限与多模块隐蔽配合**：
  * 不申报任何无障碍服务，依靠 `PushNotificationListenerService`、`dynamic_dex_loader`、全套短信读写权限、`CALL_PHONE`、`SYSTEM_ALERT_WINDOW` 与随机自签名证书（`CN=GqM8DPh6, OU=CMqbTFIH, O=9kdu551n, L=Mw7XGHPt, ST=B8WhYfob, C=5b`）实现隐蔽金融窃密。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇由原样本归档记录及本地实样分析整理；所属专题关联 [BTMobRat 与 Mamont 实测样本](../%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/Android%E4%B8%8EWeb/%5B%E4%BA%8B%E4%BB%B6%5D%20BTMobRat%E4%B8%8EMamont%E4%B8%8ECoper%E5%AE%9E%E6%B5%8BUnicode%E5%93%81%E7%89%8C%E6%B7%B7%E6%B7%86%E6%A0%B7%E6%9C%AC.md)）。
* **真实下载样本**：
  * **来源池**：MalwareBazaar（首次发现 `2025-09-20`）
  * **SHA-256**：`e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Mamont_e679380c73b2_e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Mamont_e679380c73b2cfb3.apk`
  * **本地历史归档样本路径**：[e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e679380c73b2cfb3/e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.apk)（加密归档包：[e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e679380c73b2cfb3/e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.zip)，密码 `infected`）
