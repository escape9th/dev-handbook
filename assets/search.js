(() => {
  const box = document.getElementById('chapter-search-box');
  const input = document.getElementById('chapter-search');
  const clear = document.getElementById('clear-search');
  const status = document.getElementById('search-status');
  const empty = document.getElementById('no-chapters');
  const cards = [...document.querySelectorAll('.grid .card')];
  const keywords = new Map([
    ['github', 'git 版本控制 仓库 fork pull request pr issue'],
    ['cli', 'bash powershell 终端 环境变量 shell 命令行'],
    ['network', 'tcp ip dns http https curl ping 网络协议'],
    ['web', 'html css javascript 浏览器 前端'],
    ['sql', 'sqlite mysql postgresql 数据库 join select'],
    ['redis', '缓存 nosql 键值 数据结构'],
    ['docker', '容器 镜像 dockerfile compose'],
    ['server', 'linux ssh nginx systemd 部署 云服务器 https'],
    ['workflow', 'CI/CD 测试 发布 上线 维护 工程 开发流程'],
  ]);
  function update() {
    const terms = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let count = 0;
    for (const card of cards) {
      const key = card.getAttribute('href').split('/')[0];
      const text = `${card.textContent} ${keywords.get(key) || ''}`.toLowerCase();
      card.hidden = !terms.every(term => text.includes(term));
      if (!card.hidden) count++;
    }
    status.textContent = `显示 ${count} / ${cards.length} 章`;
    empty.hidden = count !== 0;
  }
  input.addEventListener('input', update);
  clear.addEventListener('click', () => { input.value = ''; update(); input.focus(); });
  box.hidden = false;
  update();
})();
