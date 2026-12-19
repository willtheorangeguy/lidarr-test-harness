using NLog;
using NzbDrone.Common.Http;
using NzbDrone.Core.Configuration;
using NzbDrone.Core.Indexers;
using NzbDrone.Core.Indexers.Newznab;
using NzbDrone.Core.Parser;

namespace Lidarr.Plugin.Quartz;

public class QuartzIndexer : Newznab
{
    public override string Name => "Quartz";
    public QuartzIndexer(INewznabCapabilitiesProvider caps, IHttpClient client,
        IIndexerStatusService status, IConfigService config, IParsingService parser, Logger log)
        : base(caps, client, status, config, parser, log) { }
}
