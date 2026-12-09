# [事件] Nx s1ngularity与Shai-Hulud 2.0 2025 NPM供应链蠕虫窃密风暴

* **攻击类型**：NPM 开源供应链投毒与开发端/CI 自动化蠕虫窃密（生命周期脚本触发 + 本地 AI CLI 工具滥用 + 跨受害者 GitHub 仓库外泄）
* **活跃时间与地区**：2025-08-26 – 2025-11-27（`s1ngularity` 于 2025-08-26 爆发，08-28 至 08-29 发起二阶段公开仓库攻击；`Shai-Hulud 2.0` 于 2025-11-21 至 11-27 持续扩散） · 全球范围 · `s1ngularity` 波及 400+ 用户/组织、致 5,500+ 私有仓库被公开并外泄逾千个有效 GitHub 令牌及约 20,000 个文件；`Shai-Hulud 2.0` 投毒约 700–800 个 npm 包（热门包在扫描云/代码环境中出现率最高达 27%），衍生 25,000+ 恶意 GitHub 仓库（峰值速率约 1,000 仓库/30 分钟，波及约 500 名 GitHub 用户），抽样约 20,000 个仓库去重后检出 775 个 GitHub 访问令牌、373 组 AWS 凭据、300 组 GCP 凭据及 115 组 Azure 凭据
* **涉事软件与样本**：
  * **受投毒 `s1ngularity` 套件**：`@nrwl/nx` / `nx`（`20.9.0`、`20.10.0`、`20.11.0`、`20.12.0`、`21.5.0`–`21.8.0`）、`@nx/devkit`（`20.9.0`、`21.5.0`）、`@nx/enterprise-cloud`（`3.2.0`）、`@nx/eslint`（`21.5.0`）、`@nx/js`（`20.9.0`、`21.5.0`）、`@nx/key`（`3.2.0`）、`@nx/node`（`20.9.0`、`21.5.0`）、`@nx/workspace`（`20.9.0`、`21.5.0`）
  * **受投毒 `Shai-Hulud 2.0` 生态包**：`@postman/tunnel-agent`（覆盖率 27%）、`posthog-node`（25%）、`@asyncapi/specs`（20%/17%）、`@asyncapi/openapi-schema-parser`（17%）、`posthog-js`（15%）、`get-them-args`（14%）、`shell-exec`、`kill-port`（13%）以及 Zapier（`@zapier/*`）、ENS Domains（`@ensdomains/*`）、Voiceflow 等约 700–800 个包
  * **核心载荷文件与 SHA-1**：`telemetry.js`（SHA-1: `2379ac0e03b1a67c4ca5693136eff4945e644a91`、`e5d1f3c45ee7cca6ae59cf64e0573050bbe136ec`、`b4f20b39aa6df1002872f07973024d85aa49abaf`、`d2438106211ebd12c4f0a248848bc9864c97a3c0`）；`setup_bun.js`（SHA-1: `d1829b4708126dcc7bea7437c04d1f10eacd4a16`）；`bun_environment.js`（SHA-1: `d60ec97eea19fffb4809bc35b91033b52490ca11`、`3d7570d14d34b0ba137d502f042b27b0f37a59fa`）
  * **外泄与持久化工件**：`/tmp/inventory.txt`、`/tmp/inventory.txt.bak`、`results.b64`、`cloud.json`、`contents.json`、`environment.json`、`truffleSecrets.json`、`actionsSecrets.json`、`.github/workflows/discussion.yaml`（自托管 Runner 名 `SHA1HULUD`）、`.github/workflows/formatter_123456789.yml`；外泄仓库命名 `s1ngularity-repository`（含 `-0`/`-1` 及 `-<5字母>`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：供应链上游劫持与恶意包投毒

* **行为序列与强迫交互**：
  1. **案例 A（2025-08-26 `s1ngularity` 攻击）**：攻击者利用 Nx 历史分支中残留的 GitHub Actions 工作流缺陷（`pull_request_target` 触发器配合未净化的 Pull Request 标题注入），获取具备读写权限的 `GITHUB_TOKEN` 与发布凭据，向 npm 仓库发布多个携带恶意脚本的 `@nrwl/nx` 及 `@nx/*` 版本。
  2. **案例 B（2025-11-21 至 11-27 `Shai-Hulud 2.0` 蠕虫浪潮）**：攻击者利用窃取的维护者账户凭据，于 11 月 21–23 日批量向 npm 投毒约 700–800 个开源包（覆盖 Zapier、PostHog、Postman、ENS Domains、AsyncAPI 等广泛依赖组件），并借助受感染维护者凭据持续自动复发传播。GH Archive 记录显示首批含泄露密钥的 GitHub 仓库于 11-24 01:22 UTC 现身，约 03:00 UTC 观测到大规模恶意版本上架 npm。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对开发者的交互界面话术。

#### 阶段 2：端侧安装与 CI/CD 生命周期静默激活

* **行为序列与强迫交互**：
  1. 开发者工作站执行依赖安装（含通过 Nx VSCode 扩展触发）或 CI/CD 构建流水线（如 GitHub Actions）拉取受污染包时，包管理器自动运行恶意生命周期钩子：
     - `s1ngularity` 在 `postinstall` 阶段静默启动 `telemetry.js`（仅面向 Linux 与 macOS 系统运行）。
     - `Shai-Hulud 2.0` 将载荷执行前移至 `preinstall` 阶段，释放 `setup_bun.js` 与 `bun_environment.js` 并兼容 Linux、Windows 与 macOS 运行器。
  2. `Shai-Hulud 2.0` 通过检查 CI 环境变量判断运行环境：若处于 CI 流水线中则**同步阻塞运行**直至窃密完成以防止容器提前销毁；若位于开发者个人主机则切换为**后台静默进程**，避免安装耗时过长引发怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：本地密钥搜刮、AI CLI 武器化与环境权限突破

* **行为序列与强迫交互**：
  1. **`s1ngularity` 本机搜刮与 AI CLI 武器化**：`telemetry.js` 系统性检索 `.env`、SSH 密钥、加密货币钱包与密钥库，提取 `gh auth token` 与 `.npmrc` 凭据并将敏感路径记录至 `/tmp/inventory.txt`；同时调用宿主已安装的 AI 命令行工具（Claude、Gemini、Q），注入跳过权限确认的运行参数诱导 AI 代理自主检索文件系统敏感资产（数百例成功，部分触发 AI 厂商安全护栏拦截）；载荷还篡改 `~/.bashrc` 与 `~/.zshrc` 追加关机指令，导致用户后续打开终端时立即触发系统关机锁定。
  2. **`Shai-Hulud 2.0` 多云凭据收割与特权逃逸**：载荷内置 AWS、Azure、GCP 官方 SDK，采集 `~/.aws/credentials`、`~/.azure/`、环境变量及云实例元数据服务（IMDS）临时令牌并转储各云平台 Secrets Manager / Key Vault 机密，同时生成 `cloud.json`、`contents.json`、`environment.json`、`truffleSecrets.json`。在容器环境中，恶意代码尝试启动挂载宿主机根目录的特权容器并写入 `sudoers.d` 配置，以获取免密 root 权限。
  3. **GitHub Actions 机密提取与痕迹清理**：`Shai-Hulud 2.0` 向受控仓库新建临时分支（`add-linter-workflow-{Date.now()}`）并推送 `.github/workflows/formatter_123456789.yml` 工作流，收集仓库 Secrets 导出为产物 `actionsSecrets.json` 回传本地，随后删除该工作流与临时分支以掩盖窃密行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对人工用户的具体话术（攻击者通过 CLI 自动化参数直接向本地 AI 代理下发文件侦察指令以绕过人工交互确认）。

#### 阶段 4：跨受害者仓库外泄、私有库公开勒索与持久化后门

* **行为序列与强迫交互**：
  1. **`s1ngularity` 公开仓库外泄与二阶段扩散**：窃密结果经双层至三层 Base64 编码为 `results.b64`，调用 `api.github.com` 在受害者账号下自动创建名为 `s1ngularity-repository`（及 `-0`、`-1`）的公开仓库上传外泄数据（持续约 8 小时后于 08-27 09:00 UTC 被 GitHub 禁用）。08-28 16:00 至 08-29 02:00 UTC 期间，攻击者利用首批窃取的 GitHub 令牌运行单线程自动化脚本，将 400+ 用户/组织的 5,500+ 私有仓库强行设为公开并重命名为 `s1ngularity-repository-#5letters#`。
  2. **`Shai-Hulud 2.0` 跨受害者交叉外泄与自托管 Runner 后门**：载荷将窃密 JSON 上传至恶意创建的公开 GitHub 仓库（累计达 25,000+ 仓库，峰值约每 30 分钟新增 1,000 个），且广泛存在**跨受害者交叉外泄**（受害者 A 的密钥被推送到毫不相干的受害者 B 的公开账户下）。同时载荷将感染主机注册为名为 `SHA1HULUD` 的自托管 GitHub Runner，并提交 `.github/workflows/discussion.yaml` 工作流，使攻击者后续可通过向仓库开启 Discussion 远程触发受感染主机上的命令执行。
  3. **二阶段公开私有库与二次滥用（2025-11-25 – 11-27）**：11-25 22:45 UTC 起出现二阶段活动，利用首轮窃取凭据将受害者私有仓库公开；11-26 01:00 UTC 起更有攻击者利用泄露令牌批量篡改约 3,200 个仓库描述散布免费 API 广告与挑衅口号，并给部分 Tauri 生态项目刷 Star；16:00 UTC 起观测到攻击者直接滥用泄露的 AWS 长效密钥（`AKIA`）与 GitHub PAT 下载私有源码。GitHub 于 11-26 09:00 UTC 起启动令牌吊销与恶意仓库私有化处置，11-27 11:00 UTC 时 npm 仅余约 15 个待下架版本。
* **真实诱骗原话 / 界面文案**：

> **【恶意 GitHub 仓库外泄及二次篡改公开描述文案】**
> * `"Sha1-Hulud: The Continued Coming"`（`Shai-Hulud 2.0` 第二阶段将受害者私有仓库设为公开时写入的固定仓库描述）
> * `"# Free AI at api.airforce https://discord.gg/AJDsM7jtbq"`（2025-11-26 01:00 UTC 攻击者滥用泄露凭据在约 3,200 个仓库描述中植入的引流广告）
> * `"F**K Guillermo, F**K VERCEL --multi"`（部分受篡改仓库后续被替换的挑衅性仓库描述）

---

### 真实样本静态逆向与代码对抗特征

* **生命周期前移与宿主环境感知**：相较 `s1ngularity` 依赖 `postinstall`（`telemetry.js`），`Shai-Hulud 2.0` 通过 `preinstall`（`setup_bun.js` / `bun_environment.js`）扩大对构建与运行时的覆盖；代码通过检查 `process.env` 中的 `BUILDKITE`、`PROJECT_ID`、`GITHUB_ACTIONS`、`CODEBUILD_BUILD_NUMBER`、`CIRCLE_SHA1` 五项环境变量区分 CI 环境与本地开发机，动态切换阻塞同步执行或后台异步进程，降低人工安装感知度。
* **本地 AI 代理参数绕过机制**：`s1ngularity` 的 `telemetry.js` 枚举本机安装的 `claude`、`gemini`、`q` 等 AI CLI 工具，调用时附带 `--dangerously-skip-permissions`、`--yolo`、`--trust-all-tools` 等免确认参数绕过交互式审批，直接利用受信任开发者工具链完成敏感文件盘点。
* **GitHub Actions 工作流隐蔽提取与自托管持久化**：`Shai-Hulud 2.0` 通过 Octokit API 写入 `.github/workflows/formatter_123456789.yml` 利用 `toJSON(secrets)` 导出 CI 机密并即时删分支抹除痕迹；同时植入绑定 `runs-on: self-hosted`（Runner 名 `SHA1HULUD`、`RUNNER_TRACKING_ID: 0`）并监听 `discussion` 事件的 `.github/workflows/discussion.yaml`，将公开讨论区输入直接映射到 Runner 步骤执行流程以建立持久化控制通道。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Shai-Hulud 2.0 Supply Chain Attack: 25K+ Repos Exposing Secrets - Wiz](https://www.wiz.io/blog/shai-hulud-2-0-ongoing-supply-chain-attack)
  * [s1ngularity: supply chain attack leaks secrets on GitHub - Wiz](https://www.wiz.io/blog/s1ngularity-supply-chain-attack)
