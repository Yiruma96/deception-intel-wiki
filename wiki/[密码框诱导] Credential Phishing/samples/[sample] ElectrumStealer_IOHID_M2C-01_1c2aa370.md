---
title: "[sample] ElectrumStealer 携带真实 Developer ID 签名伪装 Electrum 钱包借 IOHIDManagerCreate 全局键盘监听窃取助记词实测逆向（1c2aa370）"
type: sample-analysis
category: 密码框诱导
family: ElectrumStealer
platform: macOS
sha256: 1c2aa370007ff12607d75706283310c137e4a0219094fff606b2b3a03e07fbae
package: electrum-4.0.9.dmg
app_name: "Electrum"
date_analyzed: 2026-12-06
parent_event: "../[事件] OSX-ColdRoot伪装文档图标并弹系统密码框窃取辅助功能权限.md"
attack_surface: macOS_FakeWallet_And_Keylogger
coercion_mechanisms: [trojanized_wallet_update, overprivileged_input_monitoring, developer_id_trust_abuse]
evasion_techniques: [developer_id_signed_dmg, py2app_bundled_macho, iohidmanager_global_keylog]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, ElectrumStealer, macOS, 密码框诱导, 高危权限诱导, Developer_ID签名, IOHIDManagerCreate全局键盘监听, 假加密钱包, 助记词窃取]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ElectrumStealer.zip"
sample_on_disk: true
---

# 实测样本逆向剖析：ElectrumStealer（`electrum-4.0.9.dmg` / `1c2aa370`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[ElectrumStealer.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/ElectrumStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ElectrumStealer.zip`)

> **核心归档结论**：本样本（`electrum-4.0.9.dmg`，43.1 MB，py2app 封装）是极具警示意义的 **「携带真实 Apple `Developer ID` 签名 + 高仿知名比特币轻钱包 + 申请 `IOHIDManagerCreate` 全局键盘监听权限」** 复合密码框与权限越权样本。与多数未签名窃密木马不同，攻击者盗用或申请了有效的 **`Developer ID` 开发者签名** 以绕过 macOS Gatekeeper 的「未知开发者」拦截，并在真实钱包 UI 内直接诱导用户输入钱包密码与 12/24 词助记词（`mnemonic`），同时在后台调用底层 IOKit 接口 **`IOHIDManagerCreate`** 企图跨应用监听全局键盘输入（对应 macOS `Input Monitoring` / 鸿蒙 PC 无安全 Picker 的 `ohos.permission.HOOK_KEY_EVENT` 永久手动开关），属于典型的「签名白洗 + 钱包真假难辨 + 过权键盘监听」高隐蔽威胁。

---

## 一、样本元数据与签名/API 取证

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `1c2aa370007ff12607d75706283310c137e4a0219094fff606b2b3a03e07fbae` |
| **家族 / 来源** | ElectrumStealer（Objective-See macOS Malware Collection 实测样本 `M2C-01`） |
| **载体与体积** | `ElectrumStealer/electrum-4.0.9.dmg`（43,113,241 字节，UDIF 解压 29.8 MB，py2app 打包 Python Mach-O） |
| **签名对抗特征（关键发现）** | **`code_signing_hints = ["ElectrumStealer/electrum-4.0.9.dmg:Developer_ID"]`**——具备有效 Apple Developer ID 签名，纯「未签名即恶意」规则会完全漏报！ |
| **高危输入监听 API** | **`IOHIDManagerCreate`**（底层 IOKit HID 全局键盘监听接口，触发 macOS 输入监控 TCC 授权，映射到鸿蒙 PC `ohos.permission.HOOK_KEY_EVENT`） |
| **加密资产定向指标** | `mnemonic`、`electrum`、`ELECTRUM`（针对比特币钱包口令与助记词收割） |

---

## 二、特洛伊钱包密码框 + 过权全局键盘监听双轨攻击链剖析

| 阶段 | 载体与触发点 | 攻击手法深度剖析 |
| --- | --- | --- |
| **Stage 1：恶意节点报错/钓鱼站投递 `Developer ID` 签名假升级包** | `electrum-4.0.9.dmg`（带 Developer ID 签名） | 受害者因假 Electrum 强制升级弹窗或搜索引擎广告下载 `electrum-4.0.9.dmg`；由于携带真实 Apple Developer ID 签名，Gatekeeper 不弹出「无法验证开发者」强阻断，极大提升受害者信任度。 |
| **Stage 2：原生钱包界面直接骗取钱包密码与助记词** | py2app 封装的完整 Electrum 客户端界面 | 启动后渲染与官方 Electrum 几乎无异的钱包解锁框，受害者主动输入钱包解密口令与助记词（`mnemonic`），凭据被植入在 py2app Python 字节码中的恶意钩子直接回传攻击者。 |
| **Stage 3：以钱包安全/输入法兼容借口诱导开启全局键盘监听（`IOHIDManagerCreate`）** | `IOHIDManagerCreate` → 系统「隐私与安全 → 输入监控（Input Monitoring）」 | 除自身窗口外，恶意体进一步调用 `IOHIDManagerCreate` 企图开启跨应用全局键盘监听，从而连带窃取用户在浏览器、其他交易所、硬件钱包客户端或密码管理器中的全部输入内容。 |

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **评审核心论据：为什么「品类—权限窄白名单」必须独立于签名校验？**
   - 本样本直接证明黑产已常态化使用有效 `Developer ID` 签名绕过来源校验；然而**任何合法加密货币钱包（Electrum / MetaMask / Ledger Live）仅需接收自身前景窗口内的键盘事件，绝无任何正当理由调用 `IOHIDManagerCreate` 监听全系统其他进程的全局击键**！
   - 对应到鸿蒙 PC 等桌面系统，`ohos.permission.HOOK_KEY_EVENT`（全局按键钩子）与全盘访问不同，**不存在单次安全 Picker 替代方案**，必须通过 **SG 静态品类识别 + 极窄全局按键白名单（仅允许输入法/快捷键/无障碍工具）** 实现零漏报阻断。
2. **SG 静态图谱指纹**：
   - 钱包/金融客户端（含 `electrum` / `mnemonic` 资产特征或 py2app 打包）同时导入底层全局 HID 键盘监控 API `IOHIDManagerCreate` 或 `CGEventTapCreate`，直接判定为过权窃密木马，无视其 `Developer ID` 签名。
3. **HSDR 与 3B Agent 联动防线**：
   - 监控该进程触发系统「输入监控」TCC 提示框或引导跳转系统隐私设置页时，3B Agent 依据「钱包应用不应索要全系统键盘监听权限」原则直接拦截并提示用户核对官方下载源与开发者证书归属主体。
