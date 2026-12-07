# [事件] Ostorlab剖析BeatBanker与BTMOB安卓银行木马（2026-04）：独立MediaProjection实时投屏诱饵套件与无障碍双链控屏

- **追踪批次**：`Hop-160A`
- **涉及地区**：全球
- **披露/更新时间**：2026-04
- **§0 准入自检**：Ostorlab 2026-04-28静态分析报告拆解BeatBanker/BTMOB安卓银行木马：经木马化工具App分阶段投递载荷，除无障碍服务外还专门构造独立的MediaProjection诱饵套件（FOREGROUND_SERVICE_MEDIA_PROJECTION + VirtualDisplay + ImageReader + WebSocket）骗取系统录屏同意框实现实时直播窃密（A1+A6）。

## 1. 机制与诱骗面综述

依据Ostorlab 2026年4月28日发布的《BeatBanker/BTMOB Android バンキングマルウェアの解析》：BeatBanker/BTMOB集群通过伪装实用工具App分阶段下发APK并结合原生引导链与Firebase C2信令激活下游载荷。报告重点揭示其“双独立权限诱骗”设计：除了常规的无障碍服务控屏外，其连接器单独实现了基于`MediaProjection` API的连续实时录屏流水线（`FOREGROUND_SERVICE_MEDIA_PROJECTION`、`VirtualDisplay`、`ImageReader`与WebSocket回传），并配备专门用于骗过系统投屏同意对话框的诱饵UI套件，从而在无障碍受限或需实时观察图形验证码/手势密码时仍能清晰直播受害者整机画面，同时在后台并行部署加密挖矿作为二次变现通道。

## 2. 端侧四阶段交互链

1. 受害者下载并安装伪装为日常实用工具的BeatBanker/BTMOB一阶段外壳App，由原生加载链唤醒并从Firebase接收激活指令 → 2. 下游载荷先通过图文遮罩诱导开启无障碍服务以接管设备点击与输入 → 3. 随后独立拉起专用录屏诱饵界面，诱导受害者在系统`MediaProjection`同意框中点击“立即开始”授予整屏捕获权限 → 4. 攻击者通过WebSocket实时收看受害者屏幕直播并结合无障碍执行银行盗刷，后台同步运行加密挖矿榨取算力

## 3. 核心要点提炼

> BeatBanker/BTMOB将`FOREGROUND_SERVICE_MEDIA_PROJECTION`实时投屏诱饵与无障碍控屏解耦并行，说明端侧必须对“无障碍+MediaProjection”双授权组合实施联动熔断。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态检测中对同时声明`BIND_ACCESSIBILITY_SERVICE`、`FOREGROUND_SERVICE_MEDIA_PROJECTION`与WebSocket推流库的非会议类App直接标高危；HSDR需在金融应用前台运行时自动阻断并发的`VirtualDisplay`+`ImageReader`屏流外传；page-tagger应识别录屏前置诱饵页并预警。

## 5. 一手验证来源

- [BeatBanker/BTMOB Androidバンキングマルウェアの解析 - Ostorlab Blog](https://blog.ostorlab.co/ja/beatbanker-btmob-tv-v-23-static-analysis.html)
