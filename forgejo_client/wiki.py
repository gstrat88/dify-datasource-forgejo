def list_wiki_pages(base_url: str, owner: str, repo: str, ref: str, *,
             page: int = 1, per_page: int = 1000,
             token: str | None = None, fetch: Fetch = default_fetch,
             timeout: int = 30) -> Any:
    """One page of the git-trees listing for ``ref`` (a branch name or commit sha).

    Forgejo/Gitea resolve a branch name in the ``{sha}`` slot, so the caller can
    pass the default branch directly.
    """
    return request(
        base_url, "GET",
        f"repos/{seg(owner)}/{seg(repo)}/wiki/pages",
        params={"page": page, "per_page": per_page},
        token=token, fetch=fetch, timeout=timeout,
    )
