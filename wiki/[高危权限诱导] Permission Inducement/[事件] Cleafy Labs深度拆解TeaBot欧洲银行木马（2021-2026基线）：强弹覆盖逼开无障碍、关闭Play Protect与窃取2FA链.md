# [事件] Cleafy Labs 深度拆解 TeaBot 欧洲银行木马（2021–2026 基线）：强弹覆盖逼开无障碍、关闭 Play Protect 与窃取 2FA 链

- **追踪批次**：`Hop-182A`
- **涉及地区**：欧洲（西班牙、意大利、德国、法国、荷兰及英语市场）
- **披露/更新时间**：2021-05-31
- **§0 准入自检**：符合 §0：经典基线文献完整还原 TeaBot（Anatsa）安装期利用顶部强弹悬浮窗逼迫用户接受无障碍权限、自动模拟点击批准 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、关闭 Google Play Protect、窃取 Google Authenticator 2FA 并借实时投屏实施账户接管（ATO）全链。

## 1. 机制与诱骗面综述

Cleafy Labs 发布的 TeaBot（Anatsa）首发深度技术拆解报告，奠定了现代 Android 无障碍银行木马 L0–L4 诱导链的经典范式。该木马通过首阶段 Dropper 动态加载第二阶段 `.dex` 载荷并上报已装应用 JSON 清单匹配目标银行（覆盖西/意/德/法/荷/英六语种），其核心端侧机制包括：安装期持续弹出置顶覆盖窗口逼迫受害者授予“观察您的操作、检索窗口内容、执行任意手势”三大无障碍子权限；获权后瞬间自动点击通过 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 弹窗、静默关闭 Google Play Protect、调低媒体/铃声音量静音，并结合覆盖钓鱼、短信隐藏拦截、窃取 Google Authenticator 动态验证码与实时屏幕共享直接完成真机账户接管（ATO），彻底规避“新设备注册”风控。

## 2. 端侧四阶段交互链

1. **入口投放与目标侦察（二阶段 `.dex` + 应用清单上报）**：恶意 Dropper 安装后动态加载核心 `.dex` 载荷，并将本机已安装应用包名列表以 JSON 形式回传 C2 以匹配下发对应银行覆盖模板。
2. **强弹置顶覆盖逼开无障碍（三项核心子权限）**：利用 `SYSTEM_ALERT_WINDOW` 持续置顶弹窗施压，逼迫用户进入系统设置授予无障碍服务的“观察操作、检索窗口内容、执行手势”权限。
3. **全自动自授权与防线致盲**：获授无障碍后立即自动模拟点击批准 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 保活弹窗，同时自动关闭 Google Play Protect 并调用音频接口将设备静音。
4. **全能凭据收割与真机 ATO 接管**：对目标银行注入覆盖层窃取登录凭据与卡号，同时借检索窗口内容直接抓取 Google Authenticator 2FA 验证码、隐藏拦截短信并开启实时屏幕共享完成真机转账。

## 3. 核心要点提炼

- **确立现代 Android 无障碍银行木马四大经典技法**：置顶弹窗逼开无障碍、无障碍代点电池优化白名单、自动化关闭 Play Protect、直读 Google Authenticator 2FA 验证码。
- **真机 ATO 彻底绕过银行“新设备登录”风控**：借无障碍 + 实时屏幕共享直接在受害者已信任真机上交互操作，消除异地/陌生设备特征。
- **XOR 加密通信 + 垃圾代码 + 动态 `.dex` 加载**：早期即展现成熟的对抗静态逆向与反沙箱设计，并延续至 2026 年 Anatsa 变种。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：建立 Dropper 动态加载加密 `.dex`、上报全量已装包名 JSON 及同时声明无障碍/悬浮窗/短信/音频静音权限的经典银行木马规则基线。
- **HSDR（高危行为动态审计）**：拦截第三方无障碍服务自动点击 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 对话框或导航至 Google Play Protect 设置页，禁止非系统进程读取 Google Authenticator 等 2FA 应用窗口内容。
- **page-tagger（端侧界面意图分类）**：识别安装期高频强弹阻塞交互的“必须开启无障碍才能继续”勒索式权限引导浮窗。
- **3B Agent（端侧多模态语义研判）**：结合“强弹覆盖逼开无障碍 + 自动关闭 Play Protect + 读取 2FA 窗口”三重高危动作，自动判定为 TeaBot/Anatsa 类银行接管木马并强力阻断。

## 5. 一手验证来源

- [TeaBot, a new Android malware targeting banks in Europe - Cleafy Labs](https://www.cleafy.com/cleafy-labs/teabot)
