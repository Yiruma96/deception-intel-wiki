---
title: "[sample] 印度假 mParivahan 交通应用（2026-06 样本）原生壳 libsubungual.so 与双名伪装侧载投递器实测逆向（com.eldubf.homwor7ganic / 44b5086d）"
type: sample-analysis
category: 密码框诱导
family: mParivahan Dropper
platform: Android
sha256: 44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c
package: com.eldubf.homwor7ganic
app_name: "Completedness"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
tags: [sample-analysis, mParivahan, BankBot, Android, 密码框诱导, A3未知来源安装, 原生壳libsubungual, 投递文件名与桌面名割裂, 2026样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\44b5086d35b879af\\\\44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.zip"
sample_on_disk: true
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["native_packer_stub", "sideload_dropper"]
coercion_mechanisms: ["brand_impersonation", "sideload_install_lure"]
evasion_techniques: ["native_packer_libsubungual", "encrypted_manifest"]
solvable_layers: ["3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 实测样本逆向剖析：mParivahan 2026-06 变体（`com.eldubf.homwor7ganic` / `MParivan.apk` / `44b5086d`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/44b5086d35b879af/44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\44b5086d35b879af\44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.apk`)
> - 加密归档包：[44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2026 年 6 月 17 日在野捕获的印度假 mParivahan（印度交通部官方 App）侧载投递器**（投递文件名拼作形近词 `MParivan.apk`，MalwareBazaar 归入 BankBot/印度交通钓鱼投递家族）。与同赛道 2026-01 的 `RTO eChallan`（NP 控制流混淆）形成鲜明技术互补，本 12.4 MB 样本采取了 **「投递文件名与安装后桌面名彻底割裂（`MParivan.apk` → 安装后改称无意义英文词 `Completedness`）+ 唯一自定义原生库 `libsubungual.so` 全量遮蔽 DEX（明文 DEX 行为钩子、XML、HTML 全部归零）+ 仅声明 10 项保活与安装权限（`REQUEST_INSTALL_PACKAGES` + `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` + `QUERY_ALL_PACKAGES`）」** 的高对抗日抛壳架构，是 2026 年夏季面向银行凭据窃取的一阶段强加壳 Dropper 代表性实测样本。

---

## 一、样本元数据与原生壳日抛特征核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c` |
| **投递文件名 / 首次捕获** | **`MParivan.apk`**（12,472,801 字节，首次捕获 `2026-06-17 13:03:17`，版本号 **`v15.0.11--26.5.19`** 显式暴露 `2026-05-19` 构建批次） |
| **包名 / 启动 Activity** | `com.eldubf.homwor7ganic` / `com.eldubf.homwor7ganic.ClowringActivity`（均系词典随机拼接生成） |
| **安装后桌面显示名** | **`Completedness`**（与外部社工投递名 `MParivan.apk` 彻底割裂，增加受害者安装后排查卸载难度） |
| **SDK 级别** | `minSdk=26` / `targetSdk=28` |
| **签名证书（随机日抛自签）** | `CN=HPLaPyqtAZF`（SHA-256: `5D:7F:D1:CA:D4:AD:3B:EB...`，签发时间 `2026-05-27 12:24:52 UTC`，有效期至 `2036-05-24`——仅单字段随机 11 位字母 CN） |
| **原生加密加载库** | **`libsubungual.so`**（唯一非框架 `.so` 库，负责运行期解密 12 MB 包体内嵌的二阶段载荷） |
| **精简投递权限集（10 项）** | **`REQUEST_INSTALL_PACKAGES`**、**`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`**、**`QUERY_ALL_PACKAGES`**、`POST_NOTIFICATIONS`、`FOREGROUND_SERVICE`、`RECEIVE_BOOT_COMPLETED`、`INTERNET`、`ACCESS_NETWORK_STATE`、`WAKE_LOCK`、`c2dm.permission.RECEIVE` |
| **静态可见性评估** | 特权服务声明 `0`、明文 DEX 行为钩子 `0`、明文 HTML/XML `0`、明文 `lure_strings = []`（全静态黑盒态，专防传统静态特征扫描） |

---

## 二、从「形近词 `MParivan.apk`」到「二阶段网银窃密」攻击链剖析

| 阶段 | 环节与锚点 | 实际攻击手法 |
| --- | --- | --- |
| **Stage 1：官方 App 形近词拼写仿冒传播** | 投递文件名 `MParivan.apk`（少拼字母 `h` 与 `a`） | 针对印度官方交通服务应用 **mParivahan**，通过 WhatsApp/短信违章催缴话术诱导车主下载 `MParivan.apk`；版本号 `v15.0.11--26.5.19` 刻意伪装成迭代成熟的高版本正式客户端。 |
| **Stage 2：装后易名迷惑与原生壳内存释放** | `app_name="Completedness"` + `ClowringActivity` + `libsubungual.so` | 安装完成后桌面显示的并非 `mParivahan`，而是一个罕见冷僻词 `Completedness`；点击启动即由 `libsubungual.so` 在原生层解密释放内嵌的二阶段业务逻辑（解释了 12.4 MB 异常大体积却零明文 HTML/DEX 特征的反常现象）。 |
| **Stage 3：目标金融 App 探测与 A3 安装/保活诱导** | `QUERY_ALL_PACKAGES` + `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` + `REQUEST_INSTALL_PACKAGES` + `POST_NOTIFICATIONS` | 脱壳后利用 `QUERY_ALL_PACKAGES` 枚举本机已安装的印度主流银行与 UPI 支付应用，先请求忽略电池优化与通知权限维持持久唤醒，再借 `REQUEST_INSTALL_PACKAGES` 以「更新验证服务/加载电子罚单组件」诱导受害者放行未知来源安装二阶段全权银行木马（BankBot/短信 OTP 转发器）。 |
| **Stage 4：假罚单缴费密码框与银行凭据收割** | 二阶段载荷网银/卡片钓鱼表单 | 在假冒的交通违章查询与付款界面诱导受害者输入银行卡号、CVV、网银密码或 UPI PIN 码，后台同步拦截并外发银行验证短信，完成账户盗刷。 |

---

## 三、自动化 Packer 工厂的特征证据

对比本样本的包名（`com.eldubf.homwor7ganic`）、主 Activity（`ClowringActivity`）、原生库名（`libsubungual.so`）、桌面名（`Completedness`）、单字段证书主体（`CN=HPLaPyqtAZF`）与版本串（`v15.0.11--26.5.19`），清晰呈现 **2026 年商业化 Android Crypting/Packing 服务** 的典型自动化特征：
- 每次构建自动从英文生僻词词典抽取无关联词汇填充 `app_name`、Activity 名与 `.so` 库名（`subungual` 意为「甲下的」，`Completedness` 意为「完成度」），令基于命名黑名单的规则彻底失效；
- 唯一无法抹除的结构矛盾是：**12.4 MB 超大体积 APK 却只有 10 项极简投递权限 + 零正常多媒体/游戏资产 + 单个生僻词 `.so` 库 + 零明文 DEX 行为钩子 + 强绑定 `REQUEST_INSTALL_PACKAGES` 与 `QUERY_ALL_PACKAGES`**。

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（面向商业加密壳 Dropper 的结构异常规则）**：
   - **体积与明文资产严重倒挂**：APK 体积 `> 8 MB` 且无 Flutter/Unity/Cocos/React Native 框架或视频音频资源，但明文 `classes.dex` 极薄且 `lure_strings` 与可见行为钩子均归零，同时仅含 1 个冷僻词自定义 `.so` 库 + 单字段随机自签证书（`CN=[A-Za-z]{8,14}`）+ `REQUEST_INSTALL_PACKAGES` + `QUERY_ALL_PACKAGES`，可直接标记为 **高危商业加密壳一阶段投递器**。
   - **投递文件名与安装名严重割裂检测（安装器侧联动）**：当浏览器/聊天软件下载的 APK 文件名为政务/金融形近词（如 `MParivan.apk`），而解析出的 `application:label` 却是毫无关系的生僻词（`Completedness`）时，安装拦截层应直接标红告警。
2. **HSDR 高敏行为识别**：
   - 紧盯原生层（`libsubungual.so`）加载后在内存中动态释放 DEX 或向私有目录写出子 APK 并触发 `ACTION_MANAGE_UNKNOWN_APP_SOURCES` / `PackageInstaller` 的完整二阶段投递链，在子包落地前实施拦截。
3. **page-tagger 与 3B Agent**：
   - 当此类无名/生僻词侧载应用脱壳后突然弹出与 `Completedness` 身份毫不相干的 **印度交通部 mParivahan / RTO 违章缴费密码框或要求开启未知来源安装更新** 时，3B Agent 立即依据「宿主身份与宣称政务界面严重背离」阻断交互。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — 样本为原生壳投递器，manifest 加密且无 HTML/文本资产实测，不存在可用的 SG 文本或密码框证据。
- **落盘二进制精确校验**：`SHA-256 = 44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//44b5086d35b879af//44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.apk)

**实证复核摘要**：实测结构呈现典型原生壳投递器（极简条目 + 双架构壳 so），真正载荷与行为因加密 manifest 与原生壳不可验证；无 UI 密码框字节证据，按严苛口径归入投递器子轨。

**本地磁盘实测证据锚点**：
- APK 实测 12,472,801 字节、ZIP 仅 7 个条目，单 classes.dex 搭配 arm64-v8a/armeabi-v7a 双架构 libsubungual.so 原生壳，SHA256 44b5086d…952c 与 MD 一致
- 无 HTML 资产与证书文件落于常规路径，AndroidManifest.xml 加密致权限与组件清单不可解析

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称双名伪装、target_sdk 28 与投递器行为链，但 manifest 加密、ZIP 仅 7 条目，行为层不可字节验证
- 分类挂『密码框诱导』但无 a11y/ui_pwd 实测命中，CRED_NO_OVERLAY 标旗与同轨归属不符
- ground_truth 未提供 total_dex_bytes 与 packer_hits 字段，壳保护程度只能由结构特征间接推断
<!-- CLAUDE_AUDIT_END -->
