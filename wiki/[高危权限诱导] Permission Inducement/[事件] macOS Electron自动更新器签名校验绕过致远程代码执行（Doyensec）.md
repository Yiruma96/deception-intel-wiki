# [事件] macOS Electron自动更新器签名校验绕过致远程代码执行（Doyensec）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M3 `electron-updater`（`Squirrel.Mac`）自动更新签名校验绕过致远程代码执行  
> **漏洞/事件标识**：`Doyensec — Electron-Updater Signature Validation Bypass` ｜ **公开日期**：2020-02-24 ｜ **采集批次**：`Hop 237B`（`v9.5.5`）

## 1. 核心机制与权限边界绕过分析
Doyensec 披露被数万项目广泛依赖的 `electron-builder` / `electron-updater`（macOS 端底层集成 `Squirrel.Mac`）自动更新签名校验绕过漏洞：在特定更新通道与证书校验缺陷下，中间人或被控更新源可向桌面客户端投递篡改更新包并绕过代码签名核验，诱导用户点击常规“重启更新”即完成恶意载荷替换执行。

## 2. 界面诱骗与交互利用面（§0）
完全复用正规桌面软件原生的“新版本已下载，点击立即重启安装”界面，用户零防备点击确认完成木马替换。

## 3. 端侧行为序列
1. 攻击者借网络中间人或更新源劫持向存在校验缺陷的 Electron 客户端推送篡改更新包。
2. 客户端校验逻辑被绕过，向用户展示正常的软件升级重启提示框。
3. 用户点击确认重启后，篡改后的恶意版本替换原应用运行并继承其既有 macOS TCC 权限。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 原生软件更新提示“新版本已准备就绪，立即重启以应用安全更新”，彻底消除用户戒心。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 升级 `electron-updater` 至修复版本，强制校验完整代码签名证书链与团队标识，全链路启用 HTTPS 证书固定。 |
| **HSDR（端侧检测响应）** | 监控已安装桌面应用在自动更新前后出现开发者 Team ID 变更、签名失效或非常规更新源下载行为。 |
| **page-tagger（界面识别）** | 对仿冒热门桌面软件的假升级通知与非官方更新下载站点实施风险拦截。 |
| **3B Agent（端侧智能体）** | 发现自动更新进程尝试用签名主体不符的二进制替换现有已授 TCC 权限应用时立即阻断。 |

## 6. 一手来源与溯源证据
- [Doyensec (2020-02-24) — Signature Validation Bypass Leading to RCE In Electron-Updater](https://blog.doyensec.com/2020/02/24/electron-updater-update-signature-bypass.html)
