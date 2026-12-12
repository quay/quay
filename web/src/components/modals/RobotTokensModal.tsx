import {
  Alert,
  Button,
  ClipboardCopy,
  ClipboardCopyVariant,
  Flex,
  FlexItem,
  MenuToggle,
  MenuToggleElement,
  Select,
  SelectOption,
  Spinner,
  Tab,
  TabTitleIcon,
  TabTitleText,
  Tabs,
  Content,
  ContentVariants,
} from '@patternfly/react-core';
import {
  AngleRightIcon,
  CodeIcon,
  DockerIcon,
  KeyIcon,
} from '@patternfly/react-icons';
import {useState} from 'react';
import KubernetesIcon from 'src/assets/kubernetes.svg';
import KubernetesGreyIcon from 'src/assets/kubernetes-grey.svg';
import PodmanIcon from 'src/assets/podman.svg';
import PodmanGreyIcon from 'src/assets/podman-grey.svg';
import {useQuayConfig} from 'src/hooks/UseQuayConfig';
import {useOrganizations} from 'src/hooks/UseOrganizations';
import {useCurrentUser} from 'src/hooks/UseCurrentUser';
import {useSuperuserPermissions} from 'src/hooks/UseSuperuserPermissions';
import {useRobotToken} from 'src/hooks/useRobotAccounts';
import {addDisplayError} from 'src/resources/ErrorHandling';
import RobotAPITokensTab from 'src/components/modals/RobotAPITokensTab';
import {IRobotToken} from 'src/resources/RobotsResource';
import 'src/routes/RepositoriesList/css/RobotAccount.css';

const EmptyRobotToken = {
  name: '',
  created: '',
  last_accessed: '',
  description: '',
  token: '',
  unstructured_metadata: {},
};

export default function RobotTokensModal(props: RobotTokensModalProps) {
  const [activeTabKey, setActiveTabKey] = useState<string | number>(0);
  const [, setLoading] = useState<boolean>(true);
  const [tokenData, setTokenData] = useState<IRobotToken>(EmptyRobotToken);
  const [, setErr] = useState<string[]>();
  const config = useQuayConfig();
  const domain = config?.config.SERVER_HOSTNAME;
  const robotAPITokensEnabled = config?.features?.ROBOT_API_TOKENS === true;
  const {usernames, isSuperUser, isLoadingSuperUserUsers} = useOrganizations();
  const {user, loading: isLoadingUser} = useCurrentUser();
  const {canModify: canModifyAsSuperuser} = useSuperuserPermissions();
  const isUserOrganization = usernames.includes(props.namespace);
  const isNamespaceTypeLoading = isSuperUser && isLoadingSuperUserUsers;
  const isNamespaceManager =
    user?.username === props.namespace ||
    (user?.organizations ?? []).some(
      (organization) =>
        organization.name === props.namespace &&
        organization.is_org_admin === true,
    );
  const canModifyAsFullAccessSuperuser =
    canModifyAsSuperuser && config?.features?.SUPERUSERS_FULL_ACCESS === true;
  const canManageRobotCredentials =
    !!config &&
    config.registry_state !== 'readonly' &&
    !isLoadingUser &&
    (isNamespaceManager || canModifyAsFullAccessSuperuser);
  const [secretScopeSelected, setSecretScopeSelected] = useState<string>(
    domain + '/' + props.namespace,
  );
  const [isSecretScopeSelectOpen, setIsSecretScopeSelectOpen] =
    useState<boolean>(false);
  const onToggleClick = () => {
    setIsSecretScopeSelectOpen(!isSecretScopeSelectOpen);
  };
  const onSecretScopeSelect = (
    _event: React.MouseEvent<Element, MouseEvent> | undefined,
    value: string | number | undefined,
  ) => {
    setSecretScopeSelected(value as string);
    setIsSecretScopeSelectOpen(false);
  };

  const {regenerateRobotToken} = useRobotToken({
    orgName: props.namespace,
    robotAcct: props.name,
    onSuccess: (result) => {
      setLoading(false);
      setTokenData(result);
    },
    onError: (err) => {
      setErr([addDisplayError('Unable to fetch robot accounts', err)]);
      setLoading(false);
    },
  });

  const getDockerConfig = () => {
    const auths = {};
    const scope = secretScopeSelected;
    auths[scope] = {
      auth: btoa(tokenData.name + ':' + tokenData.token),
      email: '',
    };

    return JSON.stringify({auths: auths}, null, '  ');
  };

  const getEscaped = (val) => {
    let escaped = val.replace(/[^a-zA-Z0-9]/g, '-');
    if (escaped[0] == '-') {
      escaped = escaped.slice(1);
    }
    return escaped;
  };

  const getSuffixedFilename = (suffix) => {
    if (!(tokenData.name || tokenData.token)) {
      return '';
    }

    const prefix = getEscaped(tokenData.name);
    return prefix + '-' + suffix;
  };

  const getKubernetesSecretName = () => {
    if (!(tokenData.name || tokenData.token)) {
      return '';
    }

    return getSuffixedFilename('pull-secret');
  };

  const getKubernetesConfiguration = () => {
    return (
      'apiVersion: v1\n' +
      'kind: Pod\n' +
      'metadata:\n' +
      '  name: somepod\n' +
      '  namespace: all\n' +
      'spec:\n' +
      '  containers:\n' +
      '    - name: web\n' +
      `      image: ${domain}/${props.namespace}/somerepo\n` +
      '  imagePullSecrets:\n' +
      `    - name: ${getKubernetesSecretName()}`
    );
  };

  const getKubernetesContent = () => {
    const dockerConfigJson = getDockerConfig();
    return [
      'apiVersion: v1\n',
      'kind: Secret\n',
      'metadata:\n',
      '  name: ',
      getKubernetesSecretName(),
      '\n',
      'data:\n',
      '  .dockerconfigjson: ',
      btoa(dockerConfigJson),
      '\n',
      'type: kubernetes.io/dockerconfigjson',
    ];
  };

  const onClickRegenerateRobotToken = async () => {
    await regenerateRobotToken({
      namespace: props.namespace,
      robotName: props.name,
    });
  };

  const handleTabClick = (
    _event: React.MouseEvent<unknown> | React.KeyboardEvent | MouseEvent,
    tabIndex: string | number,
  ) => {
    setActiveTabKey(tabIndex);
  };

  const downloadFile = (fileContent, filename) => {
    const blob = new Blob(fileContent, {type: 'text/plain'});
    const element = document.createElement('a');
    element.href = URL.createObjectURL(blob);
    element.download = filename;
    element.click();
  };

  const downloadKubernetesFile = (filename) => {
    const fileContent = getKubernetesContent();
    downloadFile(fileContent, filename);
  };

  const kubesClusterCmd = `kubectl create -f ${props.name.replace(
    '+',
    '-',
  )}-secret.yml --namespace=NAMESPACEHERE`;

  const secretScopeOptions = [
    {value: domain + '/' + props.namespace, label: 'Organization'},
    {value: domain, label: 'Registry'},
  ];

  const secretScopeToggle = (toggleRef: React.Ref<MenuToggleElement>) => (
    <MenuToggle
      id="secret-scope-toggle"
      data-testid="secret-scope-toggle"
      ref={toggleRef}
      onClick={onToggleClick}
      isExpanded={isSecretScopeSelectOpen}
      style={
        {
          width: '200px',
        } as React.CSSProperties
      }
    >
      {
        secretScopeOptions.find(
          (option) => option.value === secretScopeSelected,
        )?.label
      }
    </MenuToggle>
  );

  return (
    <>
      <Tabs activeKey={activeTabKey} onSelect={handleTabClick} role="region">
        <Tab
          eventKey={0}
          title={
            <>
              <TabTitleIcon>
                <KeyIcon />
              </TabTitleIcon>
              <TabTitleText>Robot Account</TabTitleText>
            </>
          }
        >
          <br />
          <>
            <Content>
              <Content component={ContentVariants.h6}>
                Username & Robot account
              </Content>
              <ClipboardCopy hoverTip="Copy" clickTip="Copied" isReadOnly>
                {props.name}
              </ClipboardCopy>
              <ClipboardCopy hoverTip="Copy" clickTip="Copied" isReadOnly>
                {tokenData.token}
              </ClipboardCopy>
            </Content>
            <br />
            {canManageRobotCredentials && (
              <>
                <Alert
                  title={
                    robotAPITokensEnabled
                      ? "Regenerating replaces only this robot's static push/pull token. Robot API tokens remain valid and must be revoked separately. Previously issued registry sessions may remain valid until they expire."
                      : "Regenerating replaces this robot's static push/pull token. Previously issued registry sessions may remain valid until they expire."
                  }
                  variant="warning"
                  isPlain
                  isInline
                />
                <Button
                  variant="secondary"
                  onClick={() => onClickRegenerateRobotToken()}
                >
                  Regenerate token now
                </Button>
              </>
            )}
          </>
        </Tab>
        {robotAPITokensEnabled && (
          <Tab
            eventKey={1}
            title={
              <>
                <TabTitleIcon>
                  <CodeIcon />
                </TabTitleIcon>
                <TabTitleText>API Tokens</TabTitleText>
              </>
            }
          >
            <br />
            {isNamespaceTypeLoading ? (
              <Spinner />
            ) : (
              <RobotAPITokensTab
                namespace={props.namespace}
                robotName={props.name}
                isUserOrganization={isUserOrganization}
                canManageRobotAPITokens={canManageRobotCredentials}
              />
            )}
          </Tab>
        )}
        <Tab
          id="kubernetes-tab"
          data-testid="kubernetes-tab"
          eventKey={2}
          title={
            <>
              <TabTitleIcon>
                <img
                  src={activeTabKey == 2 ? KubernetesIcon : KubernetesGreyIcon}
                />
              </TabTitleIcon>
              <TabTitleText>Kubernetes</TabTitleText>
            </>
          }
        >
          <br />
          <Content>
            <Content component={ContentVariants.h6}>
              Step 1: Select the scope of the secret
            </Content>
            <Content component={ContentVariants.p}>
              The Kubernetes runtime can be instructed to use this secret only
              for a specific Quay organization or registry-wide.
            </Content>
            <Flex columnGap={{default: 'columnGapMd'}}>
              <FlexItem>
                <Select
                  id="secret-scope-selector"
                  data-testid="secret-scope-selector"
                  isOpen={isSecretScopeSelectOpen}
                  selected={secretScopeSelected}
                  onSelect={onSecretScopeSelect}
                  onOpenChange={(isOpen) => setIsSecretScopeSelectOpen(isOpen)}
                  toggle={secretScopeToggle}
                  shouldFocusToggleOnSelect
                >
                  {secretScopeOptions.map((option, index) => (
                    <SelectOption key={index} value={option.value}>
                      {option.label}
                    </SelectOption>
                  ))}
                </Select>
              </FlexItem>
              <FlexItem>
                <AngleRightIcon />
              </FlexItem>
              <FlexItem>
                <Content
                  id="secret-scope"
                  data-testid="secret-scope"
                  component={ContentVariants.p}
                >
                  {secretScopeSelected}
                </Content>
              </FlexItem>
            </Flex>
            <Content component={ContentVariants.h6}>
              Step 2: Download secret
            </Content>
            <Content component={ContentVariants.p}>
              Next, download the Kubernetes pull secret for the robot account:
            </Content>
            <ClipboardCopy
              isReadOnly
              isCode
              hoverTip="Copy"
              clickTip="Copied"
              variant={ClipboardCopyVariant.expansion}
              id="step-2"
              data-testid="step-2-secret"
              className="pf-v6-u-mb-sm"
            >
              {getKubernetesContent().join('')}
            </ClipboardCopy>
            <Content component={ContentVariants.p}>
              <Button
                variant="link"
                isInline
                onClick={() =>
                  downloadKubernetesFile(getSuffixedFilename('secret.yml'))
                }
              >
                {'Download ' + getSuffixedFilename('secret.yml')}
              </Button>
            </Content>
            <Content component={ContentVariants.h6}>Step 3: Submit</Content>
            <Content component={ContentVariants.p}>
              Then, submit the secret to the cluster using this command:
            </Content>
            <ClipboardCopy
              hoverTip="Copy"
              clickTip="Copied"
              variant="inline-compact"
              id="step-3"
            >
              {kubesClusterCmd}
            </ClipboardCopy>
            <Content component={ContentVariants.h6}>
              Step 4: Update Kubernetes Configuration
            </Content>
            <Content component={ContentVariants.p}>
              Finally, add a reference to the secret to your Kuberenetes pod
              config via an imagePullSecrets field. For example:
            </Content>
            <ClipboardCopy
              isReadOnly
              isCode
              hoverTip="Copy"
              clickTip="Copied"
              variant={ClipboardCopyVariant.expansion}
              id="step-4"
            >
              {getKubernetesConfiguration()}
            </ClipboardCopy>
          </Content>
        </Tab>
        <Tab
          eventKey={3}
          title={
            <>
              <TabTitleIcon>
                <img src={activeTabKey == 3 ? PodmanIcon : PodmanGreyIcon} />
              </TabTitleIcon>
              <TabTitleText>Podman</TabTitleText>
            </>
          }
        >
          <br />
          <Content>
            <Content component={ContentVariants.h6}>Podman Login</Content>
            <Content component={ContentVariants.p}>
              Enter the following command on the command line:
            </Content>
            <ClipboardCopy
              hoverTip="Copy"
              clickTip="Copied"
              isReadOnly
              id="podman-login"
            >
              {"podman login -u='" +
                tokenData.name +
                "' -p='" +
                tokenData.token +
                "' " +
                domain}
            </ClipboardCopy>
          </Content>
        </Tab>
        <Tab
          eventKey={4}
          title={
            <>
              <TabTitleIcon>
                <DockerIcon />
              </TabTitleIcon>
              <TabTitleText>Docker Login</TabTitleText>
            </>
          }
        >
          <br />
          <Content>
            <Content component={ContentVariants.h6}>Docker Login</Content>
            <Content component={ContentVariants.p}>
              Enter the following command on the command line:
            </Content>
            <ClipboardCopy
              hoverTip="Copy"
              clickTip="Copied"
              isReadOnly
              id="docker-login"
            >
              {"docker login -u='" +
                tokenData.name +
                "' -p='" +
                tokenData.token +
                "' " +
                domain}
            </ClipboardCopy>
          </Content>
        </Tab>
        <Tab
          id="docker-config-tab"
          data-testid="docker-config-tab"
          eventKey={5}
          title={
            <>
              <TabTitleIcon>
                <DockerIcon />
              </TabTitleIcon>
              <TabTitleText>Docker Configuration</TabTitleText>
            </>
          }
        >
          <br />
          <Content>
            <Content component={ContentVariants.h6}>
              Step 1: Download Docker configuration file
            </Content>
            <Content component={ContentVariants.p}>
              The following is a Docker configuration file containing the
              credentials for this robot account:
            </Content>
            <ClipboardCopy
              isReadOnly
              isCode
              hoverTip="Copy"
              clickTip="Copied"
              variant={ClipboardCopyVariant.expansion}
              id="docker-config-content"
              data-testid="docker-config-content"
              className="pf-v6-u-mb-sm"
            >
              {getDockerConfig()}
            </ClipboardCopy>
            <Content component={ContentVariants.p}>
              <Button
                variant="link"
                isInline
                data-testid="docker-config-download"
                onClick={() =>
                  downloadFile(
                    [getDockerConfig()],
                    getSuffixedFilename('auth.json'),
                  )
                }
              >
                {'Download ' + getSuffixedFilename('auth.json')}
              </Button>
            </Content>
          </Content>
          <br />
          <Alert
            title="Note that once you place this file, any existing credentials will be overwritten."
            variant="warning"
            isPlain
            isInline
          />
          <ClipboardCopy
            hoverTip="Copy"
            clickTip="Copied"
            isReadOnly
            id="docker-config-mv"
          >
            {`mv ${getSuffixedFilename('auth.json')} ~/.docker/config.json`}
          </ClipboardCopy>
        </Tab>
      </Tabs>
    </>
  );
}

interface RobotTokensModalProps {
  namespace: string;
  name: string;
}
