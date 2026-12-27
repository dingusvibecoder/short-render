import React from 'react';
import {Composition} from 'remotion';
import {Check} from './check/Full';
export const Root: React.FC = () => <Composition id="Check" component={Check} width={1080} height={1920} fps={30} durationInFrames={1155} />;
