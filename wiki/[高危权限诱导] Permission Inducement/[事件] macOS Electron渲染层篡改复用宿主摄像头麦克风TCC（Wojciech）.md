# [事件] macOS Electron渲染层篡改复用宿主摄像头麦克风TCC（Wojciech）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1 Electron 渲染层资源篡改复用宿主摄像头与麦克风 TCC 权限  
> **漏洞/事件标识**：`Wojciech Reguła — Abusing Electron Apps for TCC Bypass` ｜ **公开日期**：2019-12-18 ｜ **采集批次**：`Hop 231B`（`v9.2.5`）

## 1. 核心机制与权限边界绕过分析
Wojciech Reguła 早期披露 Electron 桌面客户端 TCC 复用攻击面：由于大量桌面通讯软件在首次通话时即获用户授予摄像头与麦克风 TCC 权限，若应用包未启用完整签名校验或运行期完整性保护，本地低权限攻击者可通过篡改渲染层网页资源或 ASAR 包借宿主身份静默调用音视频设备。

## 2. 界面诱骗与交互利用面（§0）
在用户正常使用的通讯或办公客户端外壳下静默激活硬件权限，跳过系统面向新程序的 TCC 首次授权弹窗。

## 3. 端侧行为序列
1. 本地低权限载荷识别已获摄像头与麦克风 TCC 权限且应用包可写的 Electron 客户端。
2. 修改客户端本地前端资源包以植入静默采集逻辑。
3. 待客户端正常启动后借其合法身份免弹窗访问摄像头、麦克风或受保护用户目录。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 复用用户高频打开的正规通讯软件界面，无任何陌生程序图标或新增系统授权弹窗。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 启用 macOS 应用包完整签名验证、ASAR 完整性校验与只读受保护安装路径权限。 |
| **HSDR（端侧检测响应）** | 监控 `/Applications` 下 Electron 应用的 `app.asar` 及前端资源文件遭非更新器进程异常修改。 |
| **page-tagger（界面识别）** | 对仿冒桌面客户端补丁、汉化包或主题插件诱导替换应用内部资源文件的下载页进行告警。 |
| **3B Agent（端侧智能体）** | 发现非官方更新流程篡改已获高危 TCC 权限应用内部资源包时立即阻断并提示重装官方版本。 |

## 6. 一手来源与溯源证据
- [Wojciech Reguła (2019-12-18) — Abusing Electron Apps to Bypass macOS' Security Controls](https://wojciechregula.blog/post/abusing-electron-apps-to-bypass-macos-security-controls/)
