---
sha256: 8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4
family: "Cerberus"
package: "com.cave.series"
app_name: "ANDROID GUNCELLEME (桌面名为27个空格隐藏)"
track: 密码框诱导
source: MalwareBazaar / 本机真机动态UTG实测
first_seen: "2023"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者侧载安装了桌面名为 27 个纯空格隐身、而无障碍与设备管理器标签伪装为土耳其语「ANDROID GUNCELLEME（安卓更新）」的 Cerberus 木马后，被诱导开启无障碍服务并激活支持强制锁屏与擦除数据的设备管理器，随后遭遇银行密码覆盖层与短信/2FA 劫持。"
---

# [深度样本剖析] Cerberus / `com.cave.series`（`8beae1f6b21c` · 27 空格隐身桌面名 × 土耳其语假“安卓更新”无障碍与擦机权限实证）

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
