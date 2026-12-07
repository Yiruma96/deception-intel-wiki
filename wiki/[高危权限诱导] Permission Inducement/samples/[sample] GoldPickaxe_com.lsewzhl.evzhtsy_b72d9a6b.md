---
sha256: b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875
family: "GoldPickaxe"
package: "com.lsewzhl.evzhtsy"
app_name: "Digital Pension"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者被假冒泰国财政部会计总署工作人员诱导侧载伪装成官方「Digital Pension」养老金应用的 GoldPickaxe APK，在无障碍设置页看到官方政务职能简介误以为是正版而开启无障碍服务，随后被应用内假活体核验引导录制人脸视频与身份证件用于 AI 换脸盗刷银行。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\b72d9a6bd2c350f4\\\\b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] GoldPickaxe与GoldKefu刷脸活体窃取木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GoldPickaxe与GoldKefu刷脸活体窃取木马.md"
deception_subtype: android_accessibility_abuse
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [深度样本剖析] GoldPickaxe / Digital Pension（`com.lsewzhl.evzhtsy` · `b72d9a6bd2c3` · 仿泰国政务无障碍与生物特征收割）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b72d9a6bd2c350f4/b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b72d9a6bd2c350f4\b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk`)
> - 加密归档包：[b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者安装高仿泰国财政部会计总署官方应用的 `Digital Pension`（`com.lsewzhl.evzhtsy`）后，在系统无障碍详情页看到逐字抄袭政府官网的泰语政务介绍而放松警惕开启无障碍权限，随后被应用内“退休金身份核验”界面诱导完成眨眼/转头刷脸录像并提交身份证，供团伙合成深伪视频绕过银行刷脸转账。

## 一、基础身份与黑产开发痕迹

- **SHA-256**：`b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875`
- **包名 / 显示名**：`com.lsewzhl.evzhtsy` / `Digital Pension`（`targetSdk=32`）
- **注册无障碍服务**：`com.ojbk.mookno.service.HelpService`（绑定 `res/xml/dmh.xml`）
  - **关键溯源指纹**：服务包名内保留中文网络用语开发痕迹 **`com.ojbk.mookno`**（与 Group-IB 披露的华语背景 `GoldFactory` 团伙高度吻合），但对外包名与图标完全本地化为泰国官方政务服务 `Digital Pension`。

## 二、实测逐字诱骗话术原话（提取自 `res/xml/dmh.xml` -> `yq1`）

本样本直接在无障碍服务配置文件 `res/xml/dmh.xml` 的 `android:description`（资源键 `yq1`）中整段抄袭泰国会计总署（กรมบัญชีกลาง / Comptroller General's Department）的官方政务应用简介，彻底掩盖无障碍控机实质：

> **泰语原话（`yq1`）**：`DigitalPensionคือแอพพลิเคชั่นจากกรมบัญชีกลางพัฒนาระบบบำเหน็จบำนาญและสวัสดิการรักษาพยาบาล (Digital Pension) เพื่อบูรณาการฐานข้อมูลภาครัฐ ปรับปรุงระบบการสั่งจ่ายและการจ่ายตรงเบี้ยหวัด บำเหน็จบำนาญ และเงินอื่นในลักษณะเดียวกัน รวมถึงเชื่อมโยงข้อมูลจากระบบจ่ายตรงเงินเดือน...`
> **中文直译**：“DigitalPension 是由泰国会计总署开发的养老金与医疗福利系统（Digital Pension）应用程序，用于整合政府数据库、改进津贴、退休金及同类款项的直接发放流程，并对接薪资直发系统……”

- **话术欺骗机理**：针对中老年退休群体，绝口不提为何需要“读取屏幕内容”或“模拟点击”，而是借用庄重的官僚政务长文占满无障碍详情页说明区，制造“这是政府正规系统升级必需组件”的权威信任错觉。

## 三、端侧行为链还原（高危权限 + 活体生物特征收割）

1. **假政务客服引流侧载**：诈骗分子通过 LINE 冒充泰国政府人员，以“领取/更新养老金福利”发送钓鱼链接诱导下载 `Digital Pension` APK。
2. **政务官文掩护开启无障碍**：启动后引导进入系统无障碍设置，受害者见到 `Digital Pension` 与官方泰语政务长文描述后点击开启 `com.ojbk.mookno.service.HelpService`。
3. **端内假 KYC 刷脸诱导**：在应用界面引导用户拍摄身份证件并配合“张嘴/眨眼/左右转头”完成所谓“退休金实名活体认证”，同步采集高清晰度人脸视频与短信验证码（若遇首次识别报错则要求重录多角度素材）。
4. **AI 换脸绕过银行生物核验**：团伙在自有设备上对银行 App 实施视频流注入（AI Deepfake 换脸），结合无障碍截获的短信验证码与设备指纹完成大额盗刷。

## 四、端侧检测智能体落地判据

- **政务/金融官方名称 × 非官方签名锚点（SG + page-tagger）**：应用显示名与无障碍描述高密度宣称“政府部委/财政/税务/养老金官方服务”，但包名为随机字母（`com.lsewzhl.evzhtsy`）、内部服务含无关开发命名（`com.ojbk.*`）且非官方政务签名，同时索要 `AccessibilityService` 与摄像头/短信权限，一档直接判定高危仿冒。
- **反“长文本掩护”盲区**：与一般黑产只有几十字符不同，本样本抄袭官方简介将无障碍描述拉长，提示 3B Agent **不能仅看说明字数长短**，必须核查「描述文本是否真正解释了无障碍权限用途」（本样本全文只讲养老金数据库整合，对无障碍功能零解释！）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,318,140 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//b72d9a6bd2c350f4//b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,318,140 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,318,140 字节），packer_hits 为空，AndroidManifest 声明 18 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS, SEND_SMS；内嵌 HTML/JS 资产 14 份。
<!-- CLAUDE_AUDIT_END -->
