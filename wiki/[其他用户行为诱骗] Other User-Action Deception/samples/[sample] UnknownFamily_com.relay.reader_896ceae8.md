---
sha256: 896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997
family: "UnknownFamily"
package: "com.relay.reader"
app_name: "Relay Reader"
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2026-12-02 06:29:03"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\896ceae836386104\\\\896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_nfc_reader", "hardcoded_c2_endpoint"]
coercion_mechanisms: ["no_social_engineering_ui"]
evasion_techniques: ["hardcoded_ip_c2", "minimal_footprint"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] UnknownFamily / com.relay.reader（`896ceae83638`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/896ceae836386104/896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\896ceae836386104\896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.apk`)
> - 加密归档包：[896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.zip`，密码 `infected`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997/](https://bazaar.abuse.ch/sample/896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997/)
- **基础元数据**：文件名 `reader-nl.apk` | 体积 `33,809` B | 标签 `apk, Banker, HCE, NFC-relay, NFCGate, NGate, NL, signed` | 首次捕获 `2026-12-02 06:29:03`
- **包结构与壳层特征**：应用名 `Relay Reader` | `minSdk=26` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 4 项权限）
- `android.permission.NFC`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.relay.reader.MainActivity`
- `com.relay.reader.DiagnosticsActivity`

### Services（前 10 个）
- 无

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://95.179.181.57:8080`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`update, pin, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含SG：无 UI 文本诱骗与密码框，SG 层无内容可判。
- **落盘二进制精确校验**：`SHA-256 = 896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//896ceae836386104//896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.apk)

**实证复核摘要**：与发射端同套的 com.relay.reader 在 dex 字符串中暴露固定 VPS 端点 hxxp://95[.]179[.]181[.]57:8080，结合 NFC+INTERNET 权限指向接触式卡片数据经网络回传的 NFC 中继读取端，而非凭证钓鱼样本。静态边界：结论基于清单与字符串级实测，方法体未展开。

**本地磁盘实测证据锚点**：
- 字符串提取出唯一外联端点 hxxp://95[.]179[.]181[.]57:8080，权限集仅 NFC/INTERNET/ACCESS_NETWORK_STATE/WAKE_LOCK，与发射端同套签名 META-INF/ANDROIDD.RSA
- apk_entries=14、单 classes.dex 30,916 字节，无 so 文件与 HTML 资产，无任何密码框或银行覆盖层痕迹

**自查纠偏记录（较旧版报告修正项）**：
- 轨道[密码框诱导]与实测不符：ui_pwd_hits/a11y_and_perm_hits 均为空，无覆盖层、无无障碍服务，纯 NFC 中继读取端
- urls 实测仅一个固定 VPS 端点而非钓鱼域名，与'凭证钓鱼页面'口径不符
<!-- CLAUDE_AUDIT_END -->
