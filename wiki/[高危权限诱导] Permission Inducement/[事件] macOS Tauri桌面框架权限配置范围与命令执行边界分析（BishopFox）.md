# [事件] macOS Tauri桌面框架权限配置范围与命令执行边界分析（BishopFox）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1/M3 Tauri 桌面框架 `tauri.macos.conf.json` 权限范围过宽与命令执行边界分析  
> **漏洞/事件标识**：`Bishop Fox — Attacking Tauri & Alternative Desktop Frameworks` ｜ **公开日期**：2026-03-03 ｜ **采集批次**：`Hop 237B`（`v9.5.5`）

## 1. 核心机制与权限边界绕过分析
Bishop Fox 深度剖析替代 Electron 的新兴 macOS 桌面框架 **Tauri** 的权限模型与攻击面：Tauri 通过 `tauri.macos.conf.json` 等配置文件声明文件系统范围（filesystem scopes）与可执行命令白名单；一旦开发者配置过宽或渲染层存在跨站脚本（XSS），恶意网页内容即可直接借宿主既有的 macOS TCC 授权调用本地文件读写或命令执行接口。

## 2. 界面诱骗与交互利用面（§0）
用户将 Tauri 桌面应用视为安全受限的轻量客户端，渲染层加载外部恶意内容时无额外系统弹窗即可越权触达本地文件与 Shell。

## 3. 端侧行为序列
1. 恶意内容通过链接跳转、预览或注入进入权限配置过宽的 macOS Tauri 应用渲染视图。
2. 脚本调用 Tauri 配置中过度暴露的文件系统或 Shell 命令桥接接口。
3. 恶意逻辑在宿主进程上下文中读写敏感本地文件或执行系统命令，完全跳过新增 TCC 授权提示。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 借轻量级现代桌面客户端正常打开外部链接或文档预览触发，全程无系统权限弹窗暴露。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 在 `tauri.macos.conf.json` 中严格收敛文件系统访问范围与可执行命令白名单，禁止通配符放行并禁用外部非可信源导航。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控 Tauri 桌面客户端异常派生 Shell 子进程或批量读取用户敏感目录。 |
| **page-tagger（界面识别）** | 识别向轻量桌面客户端内嵌视图投递恶意脚本或诱导打开未知外链的钓鱼内容。 |
| **3B Agent（端侧智能体）** | 检测到 Tauri 桌面应用在加载外部内容后触发非预期命令执行或跨目录凭据读取时立即阻断。 |

## 6. 一手来源与溯源证据
- [Bishop Fox (2026-03-03) — Beyond Electron: Attacking Alternative Desktop Application Frameworks (Tauri)](https://bishopfox.com/blog/beyond-electron-attacking-alternative-desktop-application-frameworks)
