---
sha256: 3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218
family: "AtomicStealer (AMOS)"
package: "zoom.scpt"
app_name: "System Preferences / Required App Helper (spoofed)"
track: 密码框诱导
source: MalwareBazaar / SentinelOne
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者在 macOS 上运行伪装为 Zoom 录屏助手的 AMOS 脚本（zoom.scpt）后，被剥离取消按钮、标题冒充 System Preferences 的隐藏密码对话框循环校验并窃取本机管理员开机密码，随后钥匙串、Chrome 凭据与 14 类加密钱包被打包外传。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\3803279044bccd2a\\\\3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.scpt"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.zip"
sample_on_disk: true
platform: macOS
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
deception_subtype: ui_fake_password_modal
attack_surface: ["AppleScript execution", "macOS user credential prompt"]
coercion_mechanisms: ["spoofed system authentication dialog"]
evasion_techniques: ["filename masquerade as Zoom helper", "concealed password input"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [深度样本剖析] Atomic macOS Stealer (AMOS) / `zoom.scpt`（`3803279044bc` · 单按钮无退出系统设置假密码框与本机口令真伪校验循环实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.scpt](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3803279044bccd2a/3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.scpt) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3803279044bccd2a\3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.scpt`)
> - 加密归档包：[3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者在 macOS 端打开伪装为视频会议组件的 `AMOS` 编译脚本 `zoom.scpt` 后，脚本立即弹出标题冒充 `"System Preferences"`、仅提供单个 `"Continue"` 按钮且隐藏输入字符的假认证对话框（逐字原话 `"Required App Helper. Please enter the password to start recording Zoom Meeting."`），并借助本机目录服务认证接口在死循环中反复校验密码真伪，直至拿到真实开机口令后解锁 Chrome 加密存储并窃取 `login.keychain-db` 及 14 款桌面加密钱包。

## 一、基础身份与实测静态指纹（MalwareBazaar + 本机标杆 `M1A-01`）

- **SHA-256**：`3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218`（[MalwareBazaar](https://bazaar.abuse.ch/sample/3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218/)）
- **载体形态**：`zoom.scpt`（`17,940` B AppleScript 载荷，香农熵 `5.001`）
- **目标资产覆盖**：`~/Library/Keychains/login.keychain-db`、Chromium / Firefox 浏览器凭据、Apple Notes、桌面/文档/下载目录，以及 `Electrum`、`Coinomi`、`Exodus`、`Atomic`、`Wasabi`、`Monero`、`Bitcoin Core`、`Litecoin Core`、`Dash Core`、`Electrum-LTC`、`Electron Cash`、`Dogecoin Core`、`Trezor Suite`、`Binance` 共 **14 类桌面加密钱包**。

## 二、逐字诱骗话术与强迫交互机制分析

直接提取自 `zoom.scpt` 的界面交互与验证逻辑包含四个关键强制设计：
1. **逐字诱骗原话与身份冒充**：
   - 弹窗标题冒充系统组件：**`"System Preferences"`**
   - 正文借口结合具体办公场景：**`"Required App Helper.\nPlease enter the password to start recording Zoom Meeting."`**
   - 搭配系统警告图标（`with icon caution`）与隐藏密码输入字段（`with hidden answer`）。
2. **剥离用户退出通道（单按钮 + 150 秒超时重弹）**：
   - 仅设置唯一按钮 **`buttons {"Continue"} default button "Continue"`**，彻底隐藏“取消（Cancel）”选项；同时配置 `giving up after 150`，即使用户置之不理也会在 150 秒后重新拉回前台。
3. **本机口令真伪校验循环（Credential Oracle）**：
   - 在 `getpwd()` 的 `repeat` 无限循环内调用 `checkvalid(username, password_entered)`，通过 macOS 本机目录服务认证接口（`dscl` `authonly`）实时验证输入口令是否与当前登录用户真实密码一致；一旦输入假密码则绝不退出循环、立刻重弹，直到验证通过并记录至临时文件。
4. **后置凭据提取**：拿到真实系统口令后立即尝试检索 Chrome Keychain 通用密码并拷贝 `login.keychain-db` 与钱包数据压缩回传（已脱敏 C2：`hxxp://77[.]221[.]134[.]79:5000/joinsystem`）。

## 三、面向端侧检测智能体（及鸿蒙 PC `UserIAM` 迁移）的防御判据

- **认证宿主一致性红线（一档零误报）**：操作系统级的开机/管理员密码认证框**只能由系统认证宿主进程（macOS `SecurityAgent` / 鸿蒙 PC `UserIAM`）渲染**；凡脚本解释器（`osascript`）或三方未签名应用弹出标题自称 `"System Preferences"`、仅含 `"Continue"` 无取消键且带隐藏密码输入框的模态窗，直接判定高置信恶意。
- **“关闭密码窗 → 瞬时本机目录认证校验”强时序链（HSDR）**：将「非系统进程弹出隐藏输入框 → 1 秒内触发 `dscl` 认证校验或钥匙串访问」固化为跨变体通用行为规则（可同时覆盖 `AMOS`、`Banshee`、`Odyssey` 等家族）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 文件头 magic 为 ASCII "set rele"，表明该 .scpt 头部即明文 AppleScript 源语句而非编译期加密二进制，静态字符串层可解，故保留 SG；但 ground_truth 未提供任何明文串内容供逐字核验。
- **落盘二进制精确校验**：`SHA-256 = 3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//3803279044bccd2a//3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.scpt)

**实证复核摘要**：本样本为 17,940 字节的 .scpt 文件，文件头魔数显示为明文 AppleScript 源语句（"set rele"），据此可确认其并非编译加密的不透明二进制，静态文本层具备可读性。样本以 zoom.scpt 命名，归于 [密码框诱导] 目录并与 AMOS 家族关联，符合以会议软件组件名义投递、诱导用户输入本机口令的载体形态。但需诚实界定静态边界：本地 ground_truth 仅提供哈希、大小、扩展名与头部魔数，未包含任何可核验的对话框文案、口令校验逻辑或密钥/钱包窃取字符串，原报告中所有 UI 与窃取链路细节目前均处于未经字节证实状态，应在重写时降级为待验证假设。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 为 3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218，与文件名前缀一致，文件大小 17,940 字节。
- 文件头 8 字节 magic 为 73 65 74 20 72 65 6c 65（ASCII "set rele"），说明该 .scpt 以明文 AppleScript 语句开头，非全加密或不可解二进制。
- 扩展名 scpt 与文件名 zoom.scpt 表明其以视频会议客户端组件（Zoom）名义投递，属于文件名伪装型 macOS 脚本载体。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 仅含 size/sha256/magic/ext 四项事实，未提供任何明文 AppleScript 字符串，原 MD 中 "Required App Helper..." 提示语、"System Preferences" 冒充标题、单按钮隐藏取消、死循环口令真伪校验等 UI 细节均无本地字节证据支撑。
- 原 MD 声称窃取 login.keychain-db、Chrome 凭据与 14 类加密钱包并打包外传，ground_truth 中不存在任何相关字符串或外联地址，属未经验证的行为断言。
- 原 MD 标注 analysis_depth: deep_manual，与 ground_truth 实际仅达元数据+魔数级别的取证深度不符，应下调。
<!-- CLAUDE_AUDIT_END -->
