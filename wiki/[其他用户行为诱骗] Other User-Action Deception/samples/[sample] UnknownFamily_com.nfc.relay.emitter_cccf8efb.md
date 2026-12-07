---
sha256: cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4
family: "UnknownFamily"
package: "com.nfc.relay.emitter"
app_name: "Relay Emitter"
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2026-12-02 06:28:47"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\cccf8efb1cddbdf3\\\\cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_nfc_hce", "network_sync"]
coercion_mechanisms: ["no_social_engineering_ui"]
evasion_techniques: ["battery_optimization_exemption", "minimal_footprint"]
solvable_layers: ["3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] UnknownFamily / com.nfc.relay.emitter（`cccf8efb1cdd`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/cccf8efb1cddbdf3/cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cccf8efb1cddbdf3\cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.apk`)
> - 加密归档包：[cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.zip`，密码 `infected`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4/](https://bazaar.abuse.ch/sample/cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4/)
- **基础元数据**：文件名 `emitter-alt.apk` | 体积 `29,406` B | 标签 `apk, HCE, HostApduService, NFC-relay, NGate, NL, signed` | 首次捕获 `2026-12-02 06:28:47`
- **包结构与壳层特征**：应用名 `Relay Emitter` | `minSdk=26` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 8 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.NFC`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.relay.emitter.MainActivity`

### Services（前 10 个）
- `com.relay.emitter.ApduRelayService`
- `com.relay.emitter.RelayForegroundService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`pin, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — 不含SG：无任何 UI 诱骗文本或密码框，SG 层无语义可锚定。
- **落盘二进制精确校验**：`SHA-256 = cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//cccf8efb1cddbdf3//cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.apk)

**实证复核摘要**：29KB 单 dex 的 com.nfc.relay.emitter 仅声明 NFC 主机卡模拟与网络/前台服务权限，无无障碍、无密码框、无外联字符串，判为 NFC 中继攻击工具的发射端，属轨道误分类而非凭证钓鱼样本。静态边界：仅清单与字符串级证据，方法体未反编译展开。

**本地磁盘实测证据锚点**：
- manifest_permissions 共 9 项，含 NFC、BIND_NFC_SERVICE（主机卡模拟服务绑定）、INTERNET、FOREGROUND_SERVICE_DATA_SYNC 与 REQUEST_IGNORE_BATTERY_OPTIMIZATIONS，但 a11y_and_perm_hits 为空
- apk_entries=10，仅 classes.dex（total_dex_bytes=27,044），so_files/html_assets 均为空，urls 为空，签名证书为 META-INF/ANDROIDD.RSA

**自查纠偏记录（较旧版报告修正项）**：
- 轨道[密码框诱导]与实测不符：ui_pwd_hits/a11y_and_perm_hits 均为空、CRED_NO_OVERLAY，无密码框与无障碍滥用
- 包名 com.nfc.relay.emitter 与应用名 'Relay Emitter' 指向 NFC 中继发射端工具，urls 为空，与凭证钓鱼页面无共同特征
- E8-MISSING-TAXONOMY-FIELDS / E8-MISSING-SOURCE-POOL 标记与 MD 内 source: MalwareBazaar 字段存在解析口径冲突
<!-- CLAUDE_AUDIT_END -->
