---
title: "[sample] WebHTML_HTMLSmuggling_MalformedTag_MixedHexBinary_287691ad（127KB畸形标签HTML走私实样：</script/script><script ~~~>抗解析器语法+十六进制与二进制混合数组编码规避静态检测）"
category: 密码框诱导
platform: Web
family: MalformedTag-HTMLSmuggling
sha256: 287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f
archive_sha256: ffad2282b73312a31897fbe34b748624de3425177b986dadbf1faf066c8243f0
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\287691ade84c692b\\287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["html_smuggling_decoder", "malformed_script_tag_parser_differential", "mixed_radix_encoding"]
coercion_mechanisms: ["none_statically_verified"]
evasion_techniques: ["malformed_script_tag", "mixed_hex_binary_charcode", "document_write_injection"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebHTML_HTMLSmuggling_MalformedTag_MixedHexBinary_287691ad（127KB畸形标签HTML走私实样：</script/script><script ~~~>抗解析器语法+十六进制与二进制混合数组编码规避静态检测）

> **一句话画像**：极具解析器对抗研究价值的 **126.9 KB HTML 走私/动态钓鱼实样**（`287691ade84c`）：文件开篇故意构造畸形标签 **`</script/script><script ~~~>`** 利用现代浏览器宽容容错（HTML5 Quirks）与严格 XML/正则安全网关之间的**解析差异（Parser Differential）**逃逸脚本提取，主体更创新地将目标脚本字符**交替编码为十六进制（`'3c'`, `'72'`）与 7 位二进制（`'1110011'`, `'1100011'` -> `<script src="ht...`）**彻底瘫痪常规单进制解码规则。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `MalformedTag-HTMLSmuggling` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `27987136e29b3032ad40982c8b7c2e168112c9601e08da806119dcba615524b5.html` / `2024-10-02` / `126,906` 字节 |
| 网页形态 / 标题 / 特征标记 | `html` / `无静态标题` / `js_obf` |
| 本地解包实体路径 | [287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/287691ade84c692b/287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\287691ade84c692b\287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.html`) |
| 本地加密归档包（密码 `infected`） | [287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **解析器差异（`</script/script><script ~~~>`）+ 混合 16/2 进制双对抗实证**：手工解码首 12 项数组 `['3c','1110011','1100011','72','1101001','70','74','20','1110011','72','1100011','111101','22','68','74']` 逐字节还原为 `<script src="ht...`，直观展现纯正则/浅层静态 HTML 网关面临的真实绕过风险，证明 `page-tagger` 必须在真实浏览器渲染后 DOM/运行期执行检测。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_html_smuggling_malformed_parser_evasion, web_dynamic_credential_phish_loader`
  - 诱导/胁迫机制：`email_html_attachment_auto_decode_lure`
  - 规避与对抗特征：`malformed_script_tag_tilde_parser_differential, mixed_hex_and_binary_charcode_array_127kb`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在 HTML 静态审计中采用 HTML5 兼容宽容分词器并识别「`</script/script>` / `<script ~~~>` 畸形标签 + 超长混合 2/16 进制字符数组」的高置信度恶意指纹。
  - **page-tagger / 3B-Agent**：在浏览器真实渲染展开后的最终 DOM 树上捕获其动态注入的外部钓鱼脚本或登录表单，免疫任意编码变形。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — HTML 主体为明文 JS 解码器与混合进制数组，SG 可还原解码逻辑与首尾内容；但解码后的完整页面未提供，页面级 UI 判定超出当前静态证据边界。
- **落盘二进制精确校验**：`SHA-256 = 287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/287691ade84c692b/287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.html)

**实证复核摘要**：本地实测确认该 126,906 字节 HTML 为解析器对抗式走私解码器：以畸形 </script/script><script ~~~> 标签绕过脚本提取，主体为十六进制与 7 位二进制混编的字符数组，经 CharCode 还原后由 document[.]write 运行期重建页面；解码首段可见对 cdnjs 上 crypto-js 4[.]1[.]1 的依赖。原始文件静态 URL 提取为空、无密码输入框，解码后的完整页面与是否存在 eFax 类假登录/凭证表单不在 ground_truth 中，无法验证。按零信任口径，该样本可证实的是 HTML smuggling 混淆加载能力，『动态凭证钓鱼加载器』与配套钓鱼 UI 仍属未验证假设，应降级表述。

**本地磁盘实测证据锚点**：
- 文件 126,906 字节，首部为畸形标签 </script/script><script ~~~>，随后进入 let arr = [...] 混合进制字符数组。
- 数组元素混用十六进制（如 '3c'、'72'）与 7 位二进制（如 '1110011'、'1100011'），尾部循环以 mixed[0] != '1' 区分进制并按 CharCode 还原，经 document[.]write 写出。
- 解码首段可还原对 hxxps://cdnjs[.]cloudflare[.]com/ajax/libs/crypto-js/4[.]1[.]1/crypto-js[.]min[.]js 的 script src 引用；ground_truth 显示 urls=[]、has_pwd_input=false。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将样本定性为『动态凭证钓鱼加载器』（web_dynamic_credential_phish_loader），但 ground_truth 中 urls=[]、has_pwd_input=false，解码后的完整页面内容未提供，登录框或凭据提交行为不可验证。
- 原始静态 URL 提取为空，但解码首段可还原 cdnjs[.]cloudflare[.]com 的 crypto-js 引用，说明 URL 提取器未处理混合进制编码；原 MD 若引用该 CDN 应标注为解码产物。
- 原 MD 平台写作 Web/HTML 不符合规范枚举（E8-PLATFORM-NONSTANDARD），canonical 应为 Web；原 MD 标注 page-tagger 可解层，但文件静态无可见页面 UI 文本，页面打标在缺少解码产物时不可用。
<!-- CLAUDE_AUDIT_END -->
