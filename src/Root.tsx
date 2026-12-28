import React from 'react';
import {Composition} from 'remotion';
import {Group} from './group/Full';
export const Root: React.FC = () => <Composition id="Group" component={Group} width={1080} height={1920} fps={30} durationInFrames={957} />;
