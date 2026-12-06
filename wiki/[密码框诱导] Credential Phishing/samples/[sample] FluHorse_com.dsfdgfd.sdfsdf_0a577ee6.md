---
sha256: 0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388
family: "FluHorse"
package: "com.dsfdgfd.sdfsdf"
app_name: "夜の恋"
track: 密码框诱导
source: MalwareBazaar / Check Point Research
first_seen: "2023-05-14"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者点击邮件/钓鱼页下载安装基于 Flutter 自绘引擎构建的 FluHorse 克隆应用（如台湾 ETC 缴费或「夜の恋」约会端），在极简三屏仿冒登录与绑卡界面输入账密/信用卡号后，被「系统繁忙请等待 10 分钟」提示拖延，同时内置短信插件静默窃取 2FA 验证码。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0a577ee60ca676e4\\0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388.zip"
sample_on_disk: true
---

# [深度样本剖析] FluHorse / 夜の恋（`com.dsfdgfd.sdfsdf` · `0a577ee60ca6` · Flutter AOT 自绘 UI 绕过 XML 树与极简权限密码框钓鱼实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0a577ee60ca676e4/0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0a577ee60ca676e4\0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388.apk`)
> - 加密归档包：[0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者安装采用 **Flutter AOT (`libapp.so`)** 开发的 `FluHorse` 克隆钓鱼 APK（本实测样本为东亚约会诱饵 `夜の恋` `com.dsfdgfd.sdfsdf`，同源系列高仿台湾远通 `ETC` 与银行客户端）后，在无任何无障碍或悬浮窗权限告警的假象下，于应用内自绘登录/银行卡表单提交敏感凭据，并在“系统处理中/繁忙请稍候 10 分钟”的拖延界面期间被 `IncomingSmsReceiver` 静默转发 2FA 短信验证码。

## 一、实测在野 APK 基础指纹与极简权限反检测设计

| 维度 | 实测逆向提取结果 | 对传统检测体系的致盲机制 |
| :--- | :--- | :--- |
| **SHA-256** | `0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388`（[MalwareBazaar](https://bazaar.abuse.ch/sample/0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388/)） | Check Point 披露报告中 Image 2 所指 `Night Love（夜の恋）` 同源实测原包 |
| **包名 / 显示名** | `com.dsfdgfd.sdfsdf` / `夜の恋` | 键盘随手敲击型包名 + 东亚约会/缴费高转化诱饵名 |
| **签名证书** | `CN=1, OU=2, O=3, L=4, ST=5, C=6`（签发 `2023-02-01`） | 明显临时手填占位字段自签名证书 |
| **总权限数（极简低噪！）** | **仅 7 项权限**：`READ_SMS`、`RECEIVE_SMS`、`READ_PHONE_STATE`、`INTERNET`、`ACCESS_NETWORK_STATE`、`ACCESS_WIFI_STATE`、`WAKE_LOCK` | **零 `AccessibilityService`、零 `SYSTEM_ALERT_WINDOW`、零 `DeviceAdmin`**，彻底绕过以高危无障碍/悬浮窗为核心特征的检测器！ |
| **渲染与代码载体** | **`Flutter = True`**（`lib/arm64-v8a/libapp.so` 3,523,480 B + `libflutter.so`）；Java 层仅 1 个入口 `MainActivity` + 1 个接收器 `com.shounakmulay.telephony.sms.IncomingSmsReceiver` | 全部登录表单、C2 逻辑与校验流程均编译进 Dart AOT 原生机器码（`libapp.so`），在 VirusTotal 上传 3 个月检出率曾为 0 |

## 二、深入 `lib/arm64-v8a/libapp.so` 提取的 Dart 模块与 C2 实证

传统 DEX 反编译几乎看不到任何业务代码；通过对本样本 `3.52 MB` 的 Dart AOT 快照 `libapp.so` 做深度符号与字符串分析，直接还原出其恶意框架结构：

- **核心自定义 Dart 源码模块（`sms_flutter` 项目实证）**：
  - `package:sms_flutter/main.dart`（主入口与权限申请调度，联动 `package:permission_handler`）
  - **`package:sms_flutter/api/login.dart`**（对应 API 端点 **`/api/login`**，负责将表单窃取的账号密码与卡片信息回传至 C2）
  - **`package:sms_flutter/views/webifrview.dart`**（内嵌高仿钓鱼网页视图载体，与 Check Point 拆解中“Dating 变体作为钓鱼站点浏览器外壳加载信用卡表单”的结论 100% 吻合！）
- **实测提取的 C2 / 钓鱼落地域名**：
  - `https://info1.yelove.xyz/`
  - `https://jp.yelove.xyz/home/online`
- **短信 2FA 拦截链路**：借助开源 Flutter 插件 `com.shounakmulay.telephony.sms.IncomingSmsReceiver` 监听系统短信广播，在受害者输入卡密/账密后实时将银行下发的 2FA 验证码经 `/api/login` 同源通道外传。

## 三、端侧诱导行为序列与同源话术原话（结合 Check Point 全文拆解）

1. **高针对性钓鱼邮件 + UA 斗篷精准投递**：如台湾 ETC 变体伪造 `fetc.net.tw-notice@twfetc.com` 邮件恐吓：
   > `"Dear eTag user: Your one-time toll of 128 yuan expires on January 10, 2023. To avoid a fine of 300 yuan per transaction, please use your mobile phone to click and download the Yuantong Electric Collection App as soon as possible. Pay online. https://www.fetc-net[.]com"`
   钓鱼落地页以 JS 检测 `navigator.userAgent`，仅对 Android 设备自动下发 `.apk`，对 iPhone/PC 静默跳过以规避安全研究员抓取。
2. **低摩擦单权限索取**：安装启动后仅弹出常规 `READ_SMS / RECEIVE_SMS` 权限申请，不索取令人警觉的无障碍服务或悬浮窗。
3. **三屏极简自绘密码/绑卡收割**：
   - **ETC/银行变体**：仅包含 3 个 Flutter 自绘页面——第 1 屏像素级克隆官方入口直接放上账密输入框（而正版应用首页并无登录框）→ 第 2 屏索取信用卡卡号/有效期/CVV → 第 3 屏显示 **“系统繁忙，正在处理，请等待 10 分钟（System is busy）”** 拖延界面；
   - **本实测约会变体（`夜の恋`）**：经 `webifrview.dart` 直接加载 `https://jp.yelove.xyz/home/online` 引导填写信用卡信息，同时后台挂起 `IncomingSmsReceiver`。
4. **拖延窗口期静默截获 2FA 盗刷**：在受害者耐心等待“10 分钟处理”期间，攻击者立即用窃取的卡密/账密发起真实交易，并由样本自动转发全部入站 2FA 短信完成盗刷。

## 四、面向端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）的破盲方案

- **破解 Flutter 自绘 UI 的 XML 节点树空白盲区**：Flutter 通过 Skia/Impeller 自绘引擎渲染，传统基于 Android View Hierarchy / 无障碍 XML 树提取文本与 `<EditText inputType="password">` 的机制极易拿到**空文本或稀疏节点**；端侧检测到 **`libflutter.so`/`libapp.so` + 非官方自签证书（如 `CN=1, O=3`）+ 申请 `RECEIVE_SMS` 权限** 的冷启动应用时，必须自动触发 **二档局部视觉 OCR + 3B 多模态 `page-tagger`**，直接从画面识别仿冒品牌 Logo、银行卡/密码输入框及“系统繁忙请等待 10 分钟”拖延文案。
- **行为时序强锚点（HSDR）**：锁定「非系统短信/金融签名应用在 Flutter/WebView 界面采集输入后 30 秒～10 分钟内发生 `IncomingSmsReceiver` 短信读取并立即发起明文/HTTPS POST 外传」这一跨通道因果链，即使零无障碍权限也能稳定检出。
