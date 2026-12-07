---
sha256: ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da
family: "Vultur"
package: "com.newpack.test1.baltex"
app_name: "McAfee Security"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-07-09 07:45:44"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\ef04b246dc6c3ba6\\\\ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
attack_surface: ["dynamic_payload_install", "package_enumeration"]
coercion_mechanisms: ["security_brand_impersonation"]
evasion_techniques: ["tiny_stage1_dex", "no_network_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] Vultur / com.newpack.test1.baltex（`ef04b246dc6c`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ef04b246dc6c3ba6/ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ef04b246dc6c3ba6\ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.apk`)
> - 加密归档包：[ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da/](https://bazaar.abuse.ch/sample/ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da/)
- **基础元数据**：文件名 `McAfee_Security.apk` | 体积 `4,095,458` B | 标签 `apk, vultur` | 首次捕获 `2024-07-09 07:45:44`
- **包结构与壳层特征**：应用名 `McAfee Security` | `minSdk=26` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 5 项权限）
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.newpack.test1.baltex.MainActivity`
- `com.newpack.test1.baltex.CrashActivity`

### Services（前 10 个）
- 无

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`install, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 仅 login 字符串命中、无实测假密码框或银行覆盖层 UI，SG 不构成有效判定层。
- **落盘二进制精确校验**：`SHA-256 = ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//ef04b246dc6c3ba6//ef04b246dc6c3ba619994cdbbaf010833d7164ef98d3ef04696223a132b793da.apk)

**实证复核摘要**：小体积 APK 静态实测为零无障碍的安装器/投递器雏形，权限集中于装包与包枚举，无任何硬编码网络地址；MD 标注的 Vultur 同族后续可访问性滥用不属本样本静态证据，运行时投递链受静态边界限制。

**本地磁盘实测证据锚点**：
- 实测单 dex 仅 24,164 字节、无 packer 命中，manifest 声明 REQUEST_INSTALL_PACKAGES 与 QUERY_ALL_PACKAGES，呈先装包后投递的加载器形态
- a11y_and_perm_hits 不含无障碍项，样本 4,095,458 字节、含四架构 libnative-lib.so，urls 为空数组

**自查纠偏记录（较旧版报告修正项）**：
- MD 归入高危权限诱导，但实测 a11y_and_perm_hits 无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，仅有 REQUEST_INSTALL_PACKAGES/QUERY_ALL_PACKAGES，本阶段应降为零 a11y 投递子轨
<!-- CLAUDE_AUDIT_END -->
