# [事件] SANS ISC 追踪 Macfinger 合法站点脚本注入链（2026-09）：剪贴板命令劫持与 `shell/agent` 凭据外传遥测

- **追踪批次**：`Hop-177B`
- **涉及地区**：全球（定向 macOS 主机，借合法被黑站点注入脚本分发，SANS ISC Diary 33360）
- **披露/更新时间**：2026-09-22
- **§0 准入自检**：满足 §0 准入要求：基于 SANS ISC 首次披露 Macfinger ClickFix（Diary 33360）的完整抓包遥测，还原合法网站恶意 JS 注入 -> 定向筛选 macOS 访客弹出 ClickFix -> 拉取 `/api/shell/agent` 并高频 POST `/api/credentials` 外传全链。

## 1. 机制与诱骗面综述

2026 年 9 月 22 日，SANS ISC 首次系统披露专门针对 **macOS 主机**的广谱 **Macfinger ClickFix** 攻击活动（Diary 33360）。攻击者并非自建冷门站点，而是向多家合法正常网站注入两段恶意 JavaScript，定向识别 macOS 访客并跳转至轮换 Macfinger 域名展示假验证页；受害者按指示粘贴 581 字节 ClickFix 文本至终端后，脚本下载 4.6 KB Bash 安装器与约 34 MB 的 Mach-O 二进制，随即在数十秒内查询 `ipinfo.io` 定位、从 8133 端口拉取 `/api/shell/agent`，并连续十余次向 `/api/credentials` 批量 POST 外传窃取凭据。

## 2. 端侧四阶段交互链

1. 阶段 1（合法被黑网站定向注入）：攻击者在多家合法网站植入两段 JS 脚本，仅针对 macOS 访客触发跳转至 Macfinger 诱饵域名。
2. 阶段 2（581 字节 ClickFix 终端诱骗）：诱饵页向剪贴板写入 581 字节恶意指令并引导用户打开 Terminal 粘贴运行。
3. 阶段 3（秒级拉取 34 MB 载荷与 Shell 代理）：终端执行后下载 4.6 KB Bash 脚本与 34 MB Mach-O 载荷，查询 `ipinfo.io` 并向 C2 8133 端口请求 `GET /api/shell/agent`。
4. 阶段 4（高频批量外传凭据）：在感染后短短 30 秒内连续向 `/api/credentials` 发起多轮 HTTP POST 上传受害者全量凭据与敏感信息。

## 3. 核心要点提炼

- 合法被黑网站成隐蔽入口：依托正常网站注入 JS 跳转，大幅提高传统域名信誉网关的漏检率。
- 30 秒极速失血窗口：从终端执行到连续多轮 `POST /api/credentials` 完成外传不到半分钟，必须实现毫秒级端侧阻断。
- 明确 HTTP 接口遥测：`GET /api/shell/agent`、`POST /api/t` 与 `POST /api/credentials`（8133 端口）构成高置信度网络检测特征。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：关联“终端粘贴执行外部脚本 -> 下载大体积未公证 Mach-O -> 访问 `ipinfo.io` 并向非标端口发起 `/api/shell/agent` 与 `/api/credentials` 请求”的秒级拦截图谱。
- **HSDR（高敏权限动态收敛）**：在企业出口与终端防火墙侧对非标准端口（如 8133）裸 IP HTTP 明文外传凭据实施强阻断。
- **page-tagger**：在浏览器前置层检测合法站点被注入跳转后的假人机校验弹窗与剪贴板劫持脚本。
- **3B Agent**：在终端粘贴执行触发 5 秒内识别异常大体积二进制落地与凭据目录遍历，于首轮 `/api/credentials` 外传前切断网络。

## 5. 一手验证来源

- [Macfinger ClickFix campaign - SANS Internet Storm Center](https://isc.sans.edu/diary/33360)
