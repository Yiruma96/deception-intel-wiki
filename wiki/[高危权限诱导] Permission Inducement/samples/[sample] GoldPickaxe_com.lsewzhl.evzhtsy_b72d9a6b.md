---
sha256: b72d9a6bd2c39e14169df0f124227b67eb92c179d9e07fa4948f8f7be7916f0c
family: "GoldPickaxe"
package: "com.lsewzhl.evzhtsy"
app_name: "Digital Pension"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者被假冒泰国财政部会计总署工作人员诱导侧载伪装成官方「Digital Pension」养老金应用的 GoldPickaxe APK，在无障碍设置页看到官方政务职能简介误以为是正版而开启无障碍服务，随后被应用内假活体核验引导录制人脸视频与身份证件用于 AI 换脸盗刷银行。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b72d9a6bd2c350f4\\b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip"
sample_on_disk: true
---

# [深度样本剖析] GoldPickaxe / Digital Pension（`com.lsewzhl.evzhtsy` · `b72d9a6bd2c3` · 仿泰国政务无障碍与生物特征收割）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b72d9a6bd2c350f4/b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b72d9a6bd2c350f4\b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.apk`)
> - 加密归档包：[b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者安装高仿泰国财政部会计总署官方应用的 `Digital Pension`（`com.lsewzhl.evzhtsy`）后，在系统无障碍详情页看到逐字抄袭政府官网的泰语政务介绍而放松警惕开启无障碍权限，随后被应用内“退休金身份核验”界面诱导完成眨眼/转头刷脸录像并提交身份证，供团伙合成深伪视频绕过银行刷脸转账。

## 一、基础身份与黑产开发痕迹

- **SHA-256**：`b72d9a6bd2c39e14169df0f124227b67eb92c179d9e07fa4948f8f7be7916f0c`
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
