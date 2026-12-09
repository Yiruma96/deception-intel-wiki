# 诱骗情报采集与样本入库手册

## 1. 网页 / 微信公众号 / 博客 / 报告全文抓取链路
所有接口与 Key 已迁移至 `playbooks/config/api_keys.json`（本地保密文件，不入 Git）：
1. **Firecrawl (`POST https://api.firecrawl.dev/v2/scrape`)**：默认首选，已迁移 7 组 Key 自动轮换，特别适合微信公众号文章、含图威胁报告与动态网页。
2. **Tavily Extract (`POST https://api.tavily.com/extract`)** & **Tavily Search (`POST https://api.tavily.com/search`)**：已迁移 5 组 Key 自动轮换，用于全网增量检索与正文抽取兜底。
3. **Jina Reader (`GET https://r.jina.ai/<url>`)**：免 Key 公开网页兜底。
4. **PDF / 文档转换**：优先 `PyMuPDF (fitz)` 本地抽取，复杂排版报告可调用迁移自 `llm_wiki` 的 9 组 Datalab Convert Key。

## 2. 在野软件样本检索与下载链路
1. **MalwareBazaar (`POST https://mb-api.abuse.ch/api/v1/`)**：使用 `Auth-Key`（已配置于 `api_keys.json`），支持按 `sha256`、`tag`（如 `apk`, `banker`, `mamont`, `anatsa`, `brokewell`, `godfather`, `octo`, `coper`, `ermac`, `hook`, `spyloan`, `macho`）、`signature` 检索并下载加密压缩包（解压密码 `infected`）。
2. **自动化静态逆向剖析与正交三轴入库（SCHEMA v3.0）**：`fetch_sample.py` 解析高危权限、窗口/组件配置与诱骗话术字符串，按「一个落盘安装包 = 一篇独立报告（`samples/[sample] *.md`）」就近落盘至对应机制目录（如 `wiki/[高危权限诱导] Permission Inducement/samples/` 或 `wiki/[密码框诱导] Credential Phishing/samples/`），同步备份至 `corpus/samples/reports/` 并写入 `corpus/manifest.json`。**针对高危权限与密码框赛道的新增单包报告及 `[事件]` 报告，必须统一写入 `sample_polarity`、`ui_behavior_sequence`（界面行为序列）、`ui_text_pretext`（界面文字话术主题）、`ui_text_visibility`（控件树文本可见性与对抗）与 `norm_family` 正交字段**，确保增量报告直接融入单一数据源正交分类清单，严禁另建外部未落盘 CSV 统计页。
3. **已有本地深度逆向资产联动**：可随时调用 `C:\my_huawei\APKAudit` 对高价值样本做更深层的代码面审计，将结果回写至对应样本 Wiki 页。
