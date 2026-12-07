---
sha256: 8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4
family: "Cerberus"
package: "com.cave.series"
app_name: "ANDROID GUNCELLEME (桌面名为27个空格隐藏)"
track: 密码框诱导
source: MalwareBazaar / 本机真机动态UTG实测
first_seen: "2023"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者侧载安装了桌面名为 27 个纯空格隐身、而无障碍与设备管理器标签伪装为土耳其语「ANDROID GUNCELLEME（安卓更新）」的 Cerberus 木马后，被诱导开启无障碍服务并激活支持强制锁屏与擦除数据的设备管理器，随后遭遇银行密码覆盖层与短信/2FA 劫持。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\8beae1f6b21cec17\\\\8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Cerberus__8beae1f6b2"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持.md"
deception_subtype: mobile_banking_overlay
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [深度样本剖析] Cerberus / `com.cave.series`（`8beae1f6b21c` · 27 空格隐身桌面名 × 土耳其语假“安卓更新”无障碍与擦机权限实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8beae1f6b21cec17/8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8beae1f6b21cec17\8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.apk`)
> - 加密归档包：[8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Cerberus__8beae1f6b2](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Cerberus__8beae1f6b2) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Cerberus__8beae1f6b2`)

> **§4.4 界面诱骗一句话自检**：`Cerberus` 银行木马（`com.cave.series`）采用“桌面隐身 + 设置伪装”双面命名策略——桌面 `app_name` 硬编码为 **27 个纯空白空格**使图标在手机桌面几乎隐形，而在系统无障碍与设备管理器列表中将服务标签伪装为土耳其语 **`ANDROID GUNCELLEME`（“安卓系统更新”）**，诱导受害者在假更新引导下授予全屏窗口读取权限与 `<force-lock/> + <wipe-data/>` 设备管理权，进而实施银行密码框覆盖与动态 OTP 窃取。

## 一、基础身份与双面隐身伪装指纹

| 维度 | 实测逆向提取结果 | 对抗含义 |
| :--- | :--- | :--- |
| **SHA-256** | `8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4`（同时在本地真机动态复现池 `Cerberus__8beae1f6b2` 中 9 步跑通无障碍页！） | 动静双重核验的典型 `Cerberus` 样本 |
| **包名 / 签名** | `com.cave.series`（`minSdk=25` / `targetSdk=30`）；签名证书 `CN=Android Debug, O=Unknown`（`2013-12-31` 默认调试私钥！） | 随机词组包名 + Debug 调试签名 |
| **桌面名隐身对抗** | **`app_name = '                           '`（连续 27 个 ASCII 空格！）** | 规避用户事后在桌面按名称查找卸载，并绕过基于 `app_name` 的品牌仿冒规则 |
| **无障碍 & 设备管理器伪装名** | 两者 `android:label` 均硬编码为 **`ANDROID GUNCELLEME`**（土耳其语：“Android 更新”） | 在系统授权界面冒充系统官方更新诱导受害者安心开启开关 |

## 二、实测 XML 配置与 DEX 机制剖析

```xml
<!-- res/xml/ykoojnc.xml -->
<accessibility-service
    android:accessibilityEventTypes="0x00000820"
    android:accessibilityFlags="0x00000013"
    android:canRetrieveWindowContent="true" />

<!-- res/xml/hcvtxkwgwp.xml -->
<device-admin>
  <uses-policies>
    <force-lock/>
    <wipe-data/>
  </uses-policies>
</device-admin>
```
- **DEX 实测**：通过 `DexClassLoader` 动态释放主窃密载荷，结合 `WebView.addJavascriptInterface` 注入土耳其/欧洲网银与加密交易所 HTML 伪造密码覆盖层，同时在用户尝试关闭无障碍或卸载时利用无障碍自动拦截回退，并具备远程 `force-lock` / `wipe-data` 胁迫与毁证能力。

## 三、端侧检测智能体落地判据

- **“纯空白 `app_name` × 系统更新服务标签”强矛盾规则（SG 一档零误报）**：实测 `app_name.strip() == ""`（空串或全空格，继 `GodFather` `a6ed100a` 空标签后的同类变体）却将无障碍/设备管理器标签命名为 `ANDROID GUNCELLEME` / `System Update` 并用 `Android Debug` 私钥签名，属于 **100% 恶意隐身对抗特征**，合法应用绝不会把桌面名设成 27 个空格。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,686,900 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//8beae1f6b21cec17//8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,686,900 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,686,900 字节），packer_hits 为空，AndroidManifest 声明 33 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
