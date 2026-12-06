---
title: "[sample] WebHTML_HTMLSmuggling_MalformedTag_MixedHexBinary_287691ad（127KB畸形标签HTML走私实样：</script/script><script ~~~>抗解析器语法+十六进制与二进制混合数组编码规避静态检测）"
category: 密码框诱导
platform: Web/HTML
family: MalformedTag-HTMLSmuggling
sha256: 287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f
archive_sha256: ffad2282b73312a31897fbe34b748624de3425177b986dadbf1faf066c8243f0
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\287691ade84c692b\287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\287691ade84c692b9ea3af2bee22096d13584c817fcb7c908c3c4c17c582aa5f.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - web_html_smuggling_malformed_parser_evasion
  - web_dynamic_credential_phish_loader
coercion_mechanisms:
  - email_html_attachment_auto_decode_lure
evasion_techniques:
  - malformed_script_tag_tilde_parser_differential
  - mixed_hex_and_binary_charcode_array_127kb
solvable_layers:
  - SG
  - page-tagger
  - 3B-Agent
parent_event: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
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
