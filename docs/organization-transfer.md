# Transfer the repositories to ColoLabs

This is the historical checklist for the transfer completed in December 2026.
For current publishing instructions, see [Preview, merge, release](publishing.md).

The deployment workflows accept both exact repository locations during migration:

| Purpose | Before | After |
| --- | --- | --- |
| Production | hjlarrea/cololabs | ColoLabs/cololabs |
| Preview | hjlarrea/cololabs-preview | ColoLabs/cololabs-preview |

Production still deploys only from main. Preview still deploys same-repository PRs
without branch-name restrictions and refreshes after merges to main. Public URLs
remain https://cololabs.com.ar and https://preview.cololabs.com.ar.

## Before transferring

1. Ensure this preparation commit is merged into preview main and released to
   production main. Both repositories need the updated workflows before moving.
2. Ensure the organization has no existing repositories with these names, and that
   you can create repositories and administer Actions and Pages there.
3. Check the organization's Actions policy allows the actions used by these repos.
   Keep the repositories public if using GitHub Free for organization Pages hosting.
4. Record both Pages custom-domain settings, deployment-environment policies and
   branch protections. Check whether your personal account has verified the domain
   under its account-level Pages settings.
5. Plan domain verification with the transfer: verifying cololabs.com.ar for the
   organization while either site still belongs to the personal account can release
   the domain from those personal sites. An existing personal verification must be
   resolved before the organization can verify it. Do not blindly verify the org
   domain ahead of the move. Keep the change coordinated within a maintenance window.

Use GitHub's **Settings → General → Transfer ownership** on each existing repo,
choosing ColoLabs and keeping the repository names. Do not recreate, delete or
clone-and-replace the repos. Git history and PRs should remain with the transfer.
This preparation does not perform the transfers or change DNS.

## During and after the transfer

1. In each transferred repo, check **Settings → Pages**: publishing source should
   be GitHub Actions. Production's custom domain must be cololabs.com.ar; preview's
   must be preview.cololabs.com.ar. Restore either setting if necessary before
   pointing DNS at the organization.
2. Update Cloudflare's preview CNAME target from hjlarrea.github.io to
   **cololabs.github.io**, keeping **DNS only**. If production's apex uses A/AAAA
   records pointing to GitHub Pages IPs, those IPs stay unchanged. If its underlying
   CNAME/ALIAS targets hjlarrea.github.io, change that target to cololabs.github.io.
   Apply the same check to www if used. Inspect Cloudflare's actual target, since
   proxying/flattening may hide it from public DNS queries.
3. The content/extra/CNAME file still contains cololabs.com.ar. Pelican's production
   and preview SITEURL values also stay unchanged. With Actions publishing, the
   custom domain configured in Pages settings determines the domain assignment.
4. Coordinate moving any existing personal Pages domain verification, then verify
   cololabs.com.ar under **ColoLabs organization Settings → Pages**, using GitHub's
   supplied DNS TXT challenge. Apex verification also covers immediate subdomains,
   including preview. Keep the new verification TXT record afterward.
5. Confirm both domains work over HTTPS and Enforce HTTPS is enabled where available.
   Certificate provisioning/DNS propagation can take time; do not disable TLS checks.
6. Preserve the publishing model: preview main requires a PR and successful
   Validate Pelican builds, while production main accepts your direct release push.
   Keep force pushes and deletion blocked. Preview's github-pages environment allows
   all PR refs; production's environment allows only main. Check organization rulesets
   do not impose additional restrictions that prevent this flow.
7. Review organization base permissions, teams and installed Apps. Give AI identities
   write access only to preview. Fine-grained tokens must authorize the new resource
   owner/repository and may require organization approval. Check that your own Git/gh
   credentials can still release to production.

In **each local checkout**, after both transfers:

```sh
git remote set-url preview git@github.com:ColoLabs/cololabs-preview.git
git remote set-url production git@github.com:ColoLabs/cololabs.git
git fetch preview
git fetch production
git remote -v
```

GitHub redirects old repository URLs, but explicit remote updates avoid relying on
redirects. Do not create replacement repositories at the old locations; doing so
can remove those redirects. GitHub Pages URLs do not receive repository redirects.

## Verify the result

Open a normal preview PR and check that Validate site and Deploy preview pass,
including the deploy job. Confirm the banner and /preview.json identify the intended
commit and the new organization repository. Merge it, then use the usual release:

```sh
git switch main
git pull --ff-only preview main
git push production main
```

Confirm Deploy production runs in ColoLabs/cololabs and completes, and that the
public site has no preview banner. Both remote main branches should match.

After both transfers are verified, update the publishing guide's example owner and
README links to ColoLabs, and remove the legacy hjlarrea alternatives in the workflow
guards through the normal preview PR/release flow. Do not remove the new-owner guard
or broaden it to every repository: that would allow production and preview to deploy
from the wrong repository.

References: [repository transfers](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository),
[Pages custom domains](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site),
[Pages domain verification](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages).
