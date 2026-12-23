# polaris

My personal Yum repository, containing spec files I personally maintain.
Contributions aren't expected, but if you see something worth fixing, it'll
likely be merged.

You can add the repository with the following content in
`/etc/yum.repos.d/polaris.repo`:

```dosini
[polaris]
name=polaris
baseurl=https://raw.githubusercontent.com/frostyfalls/polaris/fedora-$releasever-$basearch/
enabled=1
gpgcheck=0
```

## License

polaris is licensed under the GPLv3. See COPYING for more information.
